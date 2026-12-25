---
title: "Prompt Optimization Maturity Ladder"
aliases:
  - "Prompt 优化成熟度阶梯"
  - "L0 vibe check → L1 LLM-judge → L2 数据闭环"
created: "2026-08-04"
updated: "2026-11-07"
tags:
  - wiki
  - method
  - prompt-optimization
  - evaluation
  - decision-framework
method_type: "decision-framework"
related_concepts:
  - "[[automatic-prompt-optimization]]"
  - "[[generation-evaluation-separation]]"
  - "[[llm-as-a-judge]]"
  - "[[skillopt]]"
related_methods:
  - "[[pre-run-three-number-accounting]]"
  - "[[reward-design-three-inputs]]"
---

# Prompt Optimization Maturity Ladder（Prompt 优化成熟度阶梯）

## 摘要

回答一个比"选哪个优化工具"更早的问题：**还没有数据集、没有可验证 reward 时，prompt 该怎么优化？积累到多少数据后才值得迁移到 APO/SkillOpt 这类自动闭环工具？** 核心判断：prompt 优化的分层依据是**评估信号的成熟度**，不是改写算法的花哨程度——L0 vibe check（无评估、人改人看）→ L1 模板改写 + LLM-judge（主观评估、人闭合回路，代表工具 prompt-optimizer）→ L2 数据集 + 客观 reward 自动闭环（算法闭合回路，APO/SkillOpt/DSPy）。L1 与 L2 不是竞品而是流水线上下游：L1 负责冷启动把 prompt 写规范，L2 负责有可衡量指标后持续压榨；L1 人工迭代中积累的 bad case 就是 L2 评估集的种子。

## 适用条件

- **前置依赖**：无——本方法正是为"从零起步"设计的入口决策框架
- **适用场景**：任何需要系统化改进 prompt/skill/agent instructions 的场景；判断当前该停留在哪一层、何时迁移
- **不适用场景**：纯品味类任务（文风、语气）很难客观化，可能长期停在 L1，不必强行上 L2

## 步骤

### Step 1: 判定当前层级

- **输入**：现有评估手段
- **操作**：对照三层特征——无评估凭感觉（L0）；LLM 按 rubric 主观打分、人决定是否迭代（L1）；数据集级客观 reward、算法自动"评分→筛选→再生成"（L2）
- **输出**：当前层级定位
- **判断标准**：看**回路由谁闭合**（人 vs 算法）与**评估信号性质**（直觉/主观定性/客观可验证）

### Step 2: L0→L1——用模板改写工具把 prompt 写规范

- **输入**：原始 prompt
- **操作**：用 L1 工具（如 prompt-optimizer：meta-prompt 模板驱动单次改写 + `evaluation` 模板定性评估 + `iterate` 定向迭代）；区分 system prompt（长期资产，值得反复优化）与 user prompt（一次性，L1 够用）
- **输出**：结构规范的 prompt + 若干轮人工迭代记录
- **判断标准**：prompt 有清晰的角色/规则/工作流结构；同时**开始随手记录 bad case**（输入 + 期望输出/失败原因）

### Step 3: 攒评估集（在 L1 阶段就开始）

- **输入**：L1 迭代中的 bad case
- **操作**:持续收集"输入 + 期望输出/失败原因"对，作为未来评估集种子
- **输出**：评估集雏形
- **判断标准**：到需要 L2 时不必从零造数据

### Step 4: 判定迁移时机（两前提 + 数据量阈值）

- **输入**：任务性质 + 已积累数据量
- **操作**：核对两前提——① 任务有可量化成功标准（能写出 reward 函数）；② 数据量过阈值（见决策点表）
- **输出**：迁移/暂缓决定
- **判断标准**：两前提同时满足才迁移；数据 30~50 条可试跑但必须降噪

### Step 5: L1→L2——接入自动闭环并降噪

- **输入**：评估集 + reward 函数
- **操作**：接入 APO（agent-lightning）/SkillOpt/DSPy；**降噪优先于扩量**——同 prompt 多次采样取均值、train/val 分开、警惕 val 摆动
- **输出**：数据集驱动的自动优化闭环
- **判断标准**：优化曲线可信（噪声被摊薄）；资产可沿 APO → SFT → RL 阶梯复用

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 数据 < 10 条 | 留在 L1 | 任何自动优化都会过拟合到这几条上，分数摆动无意义 |
| 数据 30~50 条 + 可量化 reward | 可试 L2，必须降噪 | 同 prompt 多次采样取均值、train/val 分开 |
| 数据 100+ 条 | 稳定区间，投入完整闭环 | 评估噪声被摊薄，优化曲线可信 |
| 纯品味类任务（文风、语气） | 长期停留 L1 | 成功标准难客观化，写不出可靠 reward |
| 优化对象是 user prompt | 到 L1 为止 | 一次性资产，不值得为它建 eval 闭环 |
| 优化对象是 system prompt / skill / 工具描述 | 值得上 L2 | 稳定资产，一次投入反复受益 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[prompt-optimization-maturity-ladder-c01]] 分层依据是评估信号的成熟度，不是改写算法——核心差异在"回路由谁闭合"（待验证 · active）
- [[prompt-optimization-maturity-ladder-c02]] L1 与 L2 是流水线上下游而非竞品——bad case 从 L1 就开始攒（待验证 · active）
- [[prompt-optimization-maturity-ladder-c04]] prompt-optimizer 是 L1 典型实现——除单次改写外，还支持测试、评估和版本历史等功能（可用 · active）
- [[prompt-optimization-maturity-ladder-c05]] 阶梯是数据飞轮中圈的优化环节：L0→L2 每上一级人的参与从"人改人看"退到"人定评估集、算法闭合回路"；L1 用 RLHF 式主观分、L2 才可能接 RLVR 式客观分；L2→RSI 的迁移阈值尚未知（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[automatic-prompt-optimization-c08]] APO 是成熟度阶梯 L2 的起点——迁移两前提：可量化 reward + 30~50 条数据起步（待验证 · active）

**说明本页关联的 Claim**

- [[data-flywheel]] `uses` 本页：[[prompt-optimization-maturity-ladder-c05]]
- 本页 `uses` [[automatic-prompt-optimization]]：[[automatic-prompt-optimization-c08]]
- [[prompt-optimization-tool-selection]] `uses` 本页：[[prompt-optimization-maturity-ladder-c02]]
- [[rlvr]] `constrains` 本页：[[prompt-optimization-maturity-ladder-c05]]
<!-- CLAIMS:END -->

## 实践记录

（暂无——阶梯本身是从 APO/SkillOpt 实践反推的前置框架，L2 段实践见 [[automatic-prompt-optimization]] 与 [[skillopt]] 的实测记录）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[automatic-prompt-optimization]] — `uses` L2 层的代表工具；"评估噪声是第一大不稳定源"的教训是阈值设计依据
- [[skillopt]] — `uses` L2 层工具（持久 skill artifact 优化），与 APO 同层不同强项
- [[llm-as-a-judge]] — `uses` L1 层的评估机制（rubric 主观打分、pair-judge 对比）
- [[generation-evaluation-separation]] — `implements` 三层阶梯是"评估能力决定优化能力"原则的成熟度展开

## 关联方法

- [[reward-design-three-inputs]] — `uses` L2 的 reward 怎么设计：三份输入与两本账分家

## 来源

- [[Prompt优化系列02：成熟度阶梯]] — 三层阶梯、迁移阈值、prompt-optimizer 机制、system/user prompt 分工（2026-07-30）
- [[FinOps系列02：数据飞轮与RSI]] — 中圈定义、阶梯与人退出程度、L1/L2 对应 RLHF/RLVR 式信号、L2→RSI 阈值开放问题、资产折旧（2026-09-26）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 prompt-optimization-maturity-ladder `uses` reward-design-three-inputs；去掉关系 prompt-optimization-maturity-ladder `extends` pre-run-three-number-accounting；去掉关系 prompt-optimization-maturity-ladder `extends` reward-design-three-inputs｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 4958d78c
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[prompt-optimization-maturity-ladder]] `implements` [[generation-evaluation-separation]]｜—｜批准关系 [[prompt-optimization-maturity-ladder]] `implements` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 4958d78c
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[prompt-optimization-maturity-ladder]] `uses` [[llm-as-a-judge]]｜—｜批准关系 [[prompt-optimization-maturity-ladder]] `uses` [[llm-as-a-judge]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 4958d78c
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[prompt-optimization-maturity-ladder]] `uses` [[skillopt]]｜—｜批准关系 [[prompt-optimization-maturity-ladder]] `uses` [[skillopt]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 4958d78c
