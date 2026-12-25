---
title: "Reward Design Three Inputs"
aliases:
  - "Reward 设计三份输入与两本账分家"
  - "Two Ledgers of Reward Design"
created: "2026-07-16"
updated: "2026-12-18"
tags:
  - wiki
  - method
  - reward-design
  - prompt-optimization
  - evaluation
method_type: "workflow"
related_concepts:
  - "[[automatic-prompt-optimization]]"
  - "[[skillopt]]"
  - "[[generation-evaluation-separation]]"
  - "[[rlvr]]"
related_methods: []
---

# Reward Design Three Inputs（Reward 设计三份输入与两本账分家）

## 摘要

Reward 设计不是写规格，是做实验。这个工作流回答"训练用的分数该怎么定"：第一天就要凑齐**三份输入**——业务属性（问客户）、数据分布（扫标签）、基线能力（一次校准跑）；只用第一份（按业务直觉拍权重）是 video2frames 原始 reward 错配的根源。核心原则是**两本账分家**：验收分逐字节不动（历史可比、业务汇报口径），优化 reward 单独按信噪比设计（拆分 judge 降分母、饱和分量约束化还分子、确定性规则分白送零噪声信号）。业务对齐靠**盲选 A/B 反推权重**（judge 与业务盲选一致率 ≥85% 才获得代理资格），落地形态是一次一小时的共商工作坊 + 训练前锁版。改完必须重走 [[pre-run-three-number-accounting]] 三个数——判断式翻转为"值得跑"才开训。

## 适用条件

- **前置依赖**：有带标签/GT 的评估数据集；能跑一次小规模（约 100 条）baseline 校准；业务方可投入约一小时
- **适用场景**：任何以 LLM judge / 混合评分为 reward 的文本优化（APO、SkillOpt、RL 共用——reward 是三者共享的地基）；三个数算账给出"停"且归因指向 reward 结构时
- **不适用场景**：纯可验证 reward（如数学答案精确匹配）无 judge 噪声问题，不需要拆分与盲选校准；一次性实验（不值得付共商工作坊成本）

## 步骤

### Step 1: 凑齐三份输入

- **输入**：客户访谈、数据集标签、一次约 100 条的 baseline 校准跑
- **操作**：① 业务属性——字段重要性、漏报/误报不对称代价、下游消费方式（问客户）；② 数据分布——类别均衡、正例稀疏度、难度散布（扫标签，零训练成本）；③ 基线能力——各分量饱和度、judge 噪声 σ_noise（校准跑，几美元）
- **输出**：三份输入清单；每个候选分量的"饱和度 + 稀疏度 + 噪声"画像
- **判断标准**：三份都有实据；大半"问客户的问题"应转为测量动作——答案在数据里

### Step 2: 两本账分家

- **输入**：现有验收口径
- **操作**：验收分原公式逐字节不动（历史 run 可比、最终 faceoff 仍用它裁决）；另设优化 reward 只喂训练循环（候选排序 / 门控 / 反思桶），完全按信噪比设计
- **输出**：两个明确分工的评分函数
- **判断标准**:验收口径零改动；业务汇报永远用验收分和 hard 比率，优化量纲不出场——沟通层同样分家

### Step 3: 按信噪比改造优化 reward 结构

- **输入**：Step 1 的分量画像
- **操作**：四个决策逐一对症——① 合并 judge 拆成分字段半独立分（噪声按约 1/√3 收缩，分母 σ_d 降）；② 饱和分量从加权项改乘法约束（"不许退步"，死权重还给有信号分量，分子 δ 恢复）；③ 极稀疏正例诚实处理（正例撑不起统计就做独立 canary 回归套件，不进主 reward）；④ 已有硬性风格规则用正则/词数确定性打分纳入（零噪声梯度素材，白送）
- **输出**：reward v2 设计稿（结构定、权重为初始值）
- **判断标准**：每个结构决策能指到一个实测病灶；judge 噪声占 σ_d 大头时加"每字段 3 次取中位数"杠杆

### Step 4: 共商工作坊 + 盲选校准（约一小时，业务到场）

- **输入**：reward v2 设计稿、10~20 对真实输出
- **操作**：开场 10 分钟讲两本账不讲公式（拆掉"分数要变"的误解）；盲选 A/B 20 分钟——只问"哪个更好"不解释来源，逐对记录；用分数阶梯样例（0.9/0.7/0.4 各长什么样）锚定量纲；确认不对称惩罚比例；落字为凭（reward 设计文档加"业务确认记录"）
- **输出**：业务偏好记录 + 确认签字
- **判断标准**：judge 排序与业务盲选一致率 ≥85% 才获得"代理业务"资格（<85% 先修 judge rubric 再来）；不问权重、问偏好，从偏好反推权重

### Step 5: 校准跑 + 重走三个数 + 锁版

- **输入**：v2 reward、新 baseline
- **操作**：新量纲下重定 hard 阈值（按业务盲选的"可交付线"对应分位数）；重录 baseline、重测 σ/σ_d/δ_remain；判断式翻转为"值得跑"才锁版开训
- **输出**：锁版的 reward v2 + 开跑决策
- **判断标准**：一次谈透、训练前锁版——大规模训练后再改分数等于重付一遍训练成本；此后任何改版重触发同一流程

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 分量饱和（如 0.94+）无梯度信号 | 加权项 → 乘法上限约束 | 语义从"继续加分"变"不许退步"，死权重还给有信号分量 |
| 正例极稀疏（如 0.2%，各切分为 0） | 独立 canary 回归套件，不进主 reward | 个位数样本进 val 反而扭曲 gate；单独汇报召回更诚实 |
| 正例稀疏但业务关键且量够 | 过采样进 train/val + 不对称惩罚 | 漏报比误报罚得重，比例找客户确认 |
| σ_noise 占 σ_d 大头 | judge 每字段 3 次取中位数 | 3 倍 judge 调用换 √3 收缩，通常比扩 val 划算 |
| prompt 有硬性规则但 reward 不测量 | 加确定性 rule_compliance 分量 | 正则/词数可算、零噪声，免费的可优化空间 |
| judge 与盲选一致率 <85% | 先修 judge rubric 再校准 | judge 无代理资格时，训练循环的百万次打分方向不可信 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[reward-design-three-inputs-c01]] reward 设计不是写规格是做实验——第一天就需要三份输入，只用业务直觉拍权重是可在设计当时发现的缺陷（待验证 · active）
- [[reward-design-three-inputs-c02]] 两本账分家——验收分逐字节不动，优化 reward 单独按信噪比设计（待验证 · active）
- [[reward-design-three-inputs-c03]] 盲选 A/B 反推权重——不问权重问偏好，judge 一致率 ≥85% 才获得代理业务资格（待验证 · active）
- [[reward-design-three-inputs-c04]] Evaluator 与 Reward Function 的三层区别是两本账分家的理论根基（待验证 · active）
- [[reward-design-three-inputs-c06]] 量化语感闭环——偏好差分→BARS 锚定→kappa 检验→三层验证，把主观品味变成可用的 reward 输入（待验证 · active）
- [[reward-design-three-inputs-c07]] FinOps 语境下两本账同样成立：接收方验收分作历史可比业务口径不动，中圈优化 reward = 成功率 / 成本单设；RLVR 式客观分要尽可能多接，延迟稀疏处用规则校验 / PRM / 抽样复核作近端代理（待验证 · active）
- [[reward-design-three-inputs-c08]] 局部代理指标被当成最终目标，优化器会找到代理改善、目标反转的路——马自达车头面板局部总压损失降 12.8%，整车高精度仿真总阻力反而上升；用代理模型加速评估同样会被钻空子（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[llm-as-a-judge-c04]] Judge Reliability 八类偏差是 reward 噪声 σ_noise 的具体来源——研究重心已从"怎么打分"转向"分能不能信"，降噪可以按病灶选药（待验证 · active）

**说明本页关联的 Claim**

- [[cost-per-task]] `uses` 本页：[[reward-design-three-inputs-c07]]
- [[llm-as-a-judge]] `grounds` 本页：[[llm-as-a-judge-c04]]
- 本页 `constrains` [[rlvr]]：[[reward-design-three-inputs-c07]]
<!-- CLAIMS:END -->

## 实践记录

### Practice: 2026-07-15 — video2frames reward v2 设计稿

- **应用场景**：三个数算账判"停"后，溯源到 reward 结构错配，产出 v2 完整规格（judge 三字段拆分 + 乘法约束 + rule_compliance 六项检查清单 + courier canary 套件 + hard 分位数重校准）
- **实际结果**：部分成功——设计稿完成且每个结构决策对应实测病灶，但权重数字（0.45/0.20/0.10/0.25）和惩罚比例（×0.3/×0.2）是工程推理的初始值，盲选校准与新 baseline 校准跑尚未执行
- **偏差与调整**：courier 未走"过采样"分支——本数据集各切分正例数为 0，13 条正例改做独立 canary 套件
- **经验教训**：移植时逐字节兼容评分（为可比性，本身正确）会忠实继承上游 reward 缺陷，直到 held-out 实测才照出来——移植 ≠ 免检
- **置信度影响**：设计稿级证据，Claims 置信度 0.8~0.85；待盲选校准 + 判断式翻转实测后可上调
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 6

## 冲突与演进

- 2026-12-21：重复 Claim reward-design-three-inputs-c05 并入 [[llm-as-a-judge-c04]] 后删除

## 关联概念

- [[automatic-prompt-optimization]] — `implements` APO 页"真正瓶颈是 reward 设计 + 评估噪声 + 数据量"的教训在此落为可执行工作流；reward 是 APO/SkillOpt/RL 共享的地基（候选）
- [[skillopt]] — `constrains` 优化 reward 的信噪比直接决定 SkillOpt 门控是否可分辨（δ_min 减半 → gate 的 reject 重新有意义）
- [[generation-evaluation-separation]] — `implements` judge 分字段 rubric + temperature=0 + 多次取中位数是生成-评估分离在 reward 层的工程化
- [[rlvr]] — `constrains` 验证器若是代理指标，RLVR 会沿代理与目标的缝隙优化，两本账规则同样适用于训练侧

## 来源

- [[SkillOpt系列04：APO与SkillOpt联合展望]] — §五完整方法：三份输入表、错配实测证据、reward v2 规格、盲选校准流程、共商工作坊脚本
- [[SkillOpt系列03：提示词调优实战]] — 原始 reward 双指标分工（hard 验收/soft 优化）与"客户确认六问"的前身思考
- [[与AI相处之道系列02：内容工程师]] — 偏好差分/BARS/kappa/受控改写的量化语感闭环（2026-07-28）
- [[FinOps系列01：从token价格到任务花费]] — ROI 站接收方、验收口径与优化口径分开（2026-09-26）
- [[FinOps系列02：数据飞轮与RSI]] — 两本账分家作内圈安全阀、先把 reward 做稳、RLVR 近端代理（2026-09-26）
- [[GPT-6.3-Astra升级背后的后训练逻辑]] — 马自达车头面板的代理指标反转、多 agent 分区协作、代理模型被钻空子

## 修改记录

- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[reward-design-three-inputs]] `constrains` [[skillopt]]｜—｜批准关系 [[reward-design-three-inputs]] `constrains` [[skillopt]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0d772391
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 reward-design-three-inputs `implements` automatic-prompt-optimization｜—｜改为候选 [[reward-design-three-inputs]] `implements` [[automatic-prompt-optimization]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 12e6812f
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[reward-design-three-inputs]] `implements` [[generation-evaluation-separation]]｜—｜批准关系 [[reward-design-three-inputs]] `implements` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 12e6812f
