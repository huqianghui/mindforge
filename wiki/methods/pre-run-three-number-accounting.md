---
title: "Pre-Run Three-Number Accounting"
aliases:
  - "先算账再开跑——三个数判断式"
  - "σ_d / δ_min / δ_remain"
created: "2026-07-16"
updated: "2026-11-07"
tags:
  - wiki
  - method
  - prompt-optimization
  - evaluation
  - statistics
method_type: "decision-framework"
related_concepts:
  - "[[automatic-prompt-optimization]]"
  - "[[generation-evaluation-separation]]"
  - "[[skillopt]]"
related_methods:
  - "[[reward-design-three-inputs]]"
---

# Pre-Run Three-Number Accounting（先算账再开跑——三个数判断式）

## 摘要

在启动一轮 prompt/skill 优化（尤其是 APO→SkillOpt 两段式管道的第二段）之前，用三个数回答"这轮训练值不值得跑"：**σ_d**（配对差值的散布，决定评估噪声下限）、**δ_min = 2×σ_d/√n**（门控/比较在给定 val 大小下能分辨的最小真实差异）、**δ_remain**（当前候选距任务天花板的剩余提升空间，实测估计非理论推导）。判断式：`δ_remain > δ_min → 跑；δ_remain ≤ δ_min → 停（瓶颈不在 prompt）`。三个数全部从已有 eval 产物 `results.jsonl` 免费算出，时点在上一段优化结束后、下一段开跑前——几分钟的算术可以省掉一次百万 token 的无效训练。video2frames 实测把账走完的答案是"停"，且矛头指回 reward 结构（见 [[reward-design-three-inputs]]）。

## 适用条件

- **前置依赖**：已有至少一次逐任务打分的 eval 产物（每任务一行分数）；评分函数与 target 模型在算账与后续训练之间保持不变（换任何一个都要重估）
- **适用场景**：接续型优化决策（APO best 之后要不要接 SkillOpt 精修）、任何"gate 靠 val 分数 accept/reject"的文本优化开跑前、扩 val 还是加采样的预算分配
- **不适用场景**：没有逐任务分数（只有单个汇总分）时算不了 σ_d；评估集与训练目标分布严重不一致时，算出的数没有外推意义

## 步骤

### Step 1: 两次 eval 测 σ 与 σ_d

- **输入**：同一 val split 上 baseline 与种子候选（如 APO best）各一次逐任务打分（`results.jsonl`）
- **操作**：按任务 id 对齐两列分数；对单列求 std 得 σ（任务难度散布）；逐任务相减得差值列，对差值列求 std 得 σ_d。可选第四个数：同一个 skill 评两遍、逐任务差值求 std → σ_noise（纯 judge 噪声下限）
- **输出**：σ（video2frames ≈ 0.20）、σ_d（≈ 0.12）、可选 σ_noise
- **判断标准**：σ_d 显著小于 σ（配对相减剔除了任务难度这个共同因素）；若两数接近，说明两候选行为几乎不相关，需检查对齐是否正确

### Step 2: 算门控分辨率 δ_min

- **输入**：σ_d、计划的 val 大小 n
- **操作**：`SE = σ_d/√n`，`δ_min ≈ 2×SE`（95% 置信）；反解 `n ≈ (1.96×σ_d/δ)²` 可得"想分辨 δ 需要多大 val"
- **输出**：δ_min（σ_d=0.12、n=100 → δ_min≈0.024）
- **判断标准**：小于 δ_min 的真实提升在门控眼里与噪声无法区分——accept/reject 退化成抛硬币

### Step 3: 实测估计剩余空间 δ_remain

- **输入**：种子候选相对 baseline 的实测增益、各 reward 分量的饱和度
- **操作**：从分量分解看还有多少可动空间（饱和分量≈0 贡献），估计天花板；δ_remain = 天花板 − 已实现增益
- **输出**：δ_remain 区间估计（video2frames：APO best 已 +0.018，分类分量 0.94~1.00 饱和，天花板 ≈ +0.02 → δ_remain ≈ 0.002~0.02）
- **判断标准**：是实测估计不是理论推导——必须以真实 eval 分量数据为依据

### Step 4: 代入判断式并决策

- **输入**：δ_remain、δ_min
- **操作**：`δ_remain > δ_min → 跑`；`δ_remain ≤ δ_min → 停`。停时反算翻案成本作证据（分辨 +0.01 需 n≈(1.96×0.12/0.01)²≈550 条 val）
- **输出**：跑/停决策 + 成本账
- **判断标准**：决策有数字凭据；"停"时矛头应转向 reward 结构或任务天花板，而非换个优化器再试一次

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| δ_remain > δ_min（付得起的 n 下） | 接下一段优化 | 门控/比较能分辨剩余空间，训练有统计学意义 |
| δ_remain ≤ δ_min | 停，转向 reward 结构或数据 | gate 抛硬币，烧 token 原地踏步 |
| σ 与肉眼分数分布对不上 | 先画分数直方图 | σ 可能被"主峰+低分尾"混合结构撑大，尾巴可通过修 reward/数据清理 |
| σ_noise 占 σ_d 大头 | judge 每字段打 3 次取中位数 | 3 倍 judge 调用换 √3 噪声收缩，通常比扩 val 划算 |
| 需分辨的 δ 很小、翻案成本 n 巨大 | 放弃精修，改造 reward 放大分子/缩小分母 | 见 [[reward-design-three-inputs]] 的 reward v2 思路 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[pre-run-three-number-accounting-c01]] 配对比较的全部价值是把任务难度这个最大噪声源从比较中剔除——σ_d 显著小于 σ（待验证 · active）
- [[pre-run-three-number-accounting-c02]] 小于 δ_min 的真实提升在门控眼里与噪声无法区分——accept/reject 退化成抛硬币（待验证 · active）
- [[pre-run-three-number-accounting-c03]] 三个数全部从已有 eval 产物免费算出——"先算账再开跑"是几分钟算术换百万 token（待验证 · active）
<!-- CLAIMS:END -->

## 实践记录

### Practice: 2026-07-15 — video2frames（APO→SkillOpt 两段式管道决策）

- **应用场景**：APO best（+0.018）产出后，决策是否接 SkillOpt 精修
- **实际结果**：成功（判断式给出明确"停"，避免了一次预期无效的训练）
- **偏差与调整**：δ_remain 用了区间估计（0.002~0.02）而非单点；补算了翻案成本 n≈550 作为"停"的第二证据
- **经验教训**：其中大半"问客户的问题"其实是开跑前的测量动作——答案在数据里，不在客户嘴里；reward 改版后三个数全部失效，必须重录 baseline 重走流程
- **置信度影响**：方法在真实任务上闭环一次，Claims 维持 0.8~0.85；管道"翻转后再跑"的预期尚未实测
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[skillopt]] — `constrains` 判断式是 SkillOpt 门控开跑前的统计学前置检查——δ_remain ≤ δ_min 时 gate 抛硬币，训练不应启动
- [[generation-evaluation-separation]] — `implements` 算账依赖独立、逐任务的评估产物——评估质量决定三个数的可信度（候选）
- [[prompt-optimization-maturity-ladder]] — `extends` 把 L2 的评估信号判断延伸到每一轮开跑前的算账（σ_d / δ_min / δ_remain）

## 关联方法

- [[reward-design-three-inputs]] — `produces` 判断式给出"停"时，矛头指回 reward 结构——两本账分家与 reward v2 是让判断式翻转为"值得跑"的对症改造

## 来源

- [[SkillOpt系列04：APO与SkillOpt联合展望]] — §四完整方法（5 任务玩具例、公式、val 大小表、video2frames 四步实算）、§五"停"字归因
- [[SkillOpt系列03：提示词调优实战]] — 100 任务配对对决提供 σ_d/配对差值的实测数据源（+0.0210±0.0114, t=1.84）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 pre-run-three-number-accounting `extends` prompt-optimization-maturity-ladder；去掉关系 pre-run-three-number-accounting `extends` automatic-prompt-optimization｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 a3a1f6f0
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[pre-run-three-number-accounting]] `constrains` [[skillopt]]｜—｜批准关系 [[pre-run-three-number-accounting]] `constrains` [[skillopt]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a3a1f6f0
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 pre-run-three-number-accounting `implements` generation-evaluation-separation｜—｜改为候选 [[pre-run-three-number-accounting]] `implements` [[generation-evaluation-separation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 89fc4a11
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[pre-run-three-number-accounting]] `produces` [[reward-design-three-inputs]]｜—｜批准关系 [[pre-run-three-number-accounting]] `produces` [[reward-design-three-inputs]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 89fc4a11
