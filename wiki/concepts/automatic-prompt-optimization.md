---
title: "自动提示优化（APO, Automatic Prompt Optimization）"
created: "2026-06-29"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - prompt-optimization
  - apo
  - beam-search
  - textual-gradient
aliases:
  - "Text Space Optimization"
  - "文本空间优化"
  - "APO"
  - "Automatic Prompt Optimization"
  - "自动提示优化"
  - "文本梯度"
  - "Textual Gradient"
related:
  - "[[prompt-optimization-tool-selection]]"
  - "[[agent-lightning]]"
  - "[[bitter-lesson]]"
  - "[[generation-evaluation-separation]]"
  - "[[method-agnostic]]"
  - "[[reinforcement-learning]]"
  - "[[rejection-sampling-finetuning]]"
  - "[[skillopt]]"
  - "[[rl-infra-framework-selection]]"
---

# 自动提示优化（APO, Automatic Prompt Optimization）

## 摘要

APO 是一种自动把 prompt 调优的完整优化方法，核心结构是「文本梯度（生成方向）+ beam search（搜索管理）」。它把神经网络训练的"方向+搜索"二分结构搬到离散不可微的 prompt 上：因为 prompt 无法求数值梯度，就让强 LLM 充当"梯度算子"（Critic）用自然语言诊断"哪里错、往哪改"，再让另一个 LLM（Editor）照批评改写——这套思路源自 ProTeGi（Pryzant et al. 2023）。beam search 只承担搜索管理（扩展→打分→剪枝 top-k），APO 选它的首要理由是评估成本：每个候选要在验证集上跑大量贵 rollout，beam_width 把指数爆炸压成线性，又比 greedy 多留缓冲对抗评估噪声。在 agent-lightning 里，APO 是 method-agnostic 阶梯的最低一档（不动权重、最便宜），与 [[rejection-sampling-finetuning]]（RAFT）、RL 共享同一份 grader/reward，只是消费方式不同——APO 用 `sorted()[:beam_width]` 排序选 prompt。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[automatic-prompt-optimization-c01]] APO ≠ beam search——是「文本梯度 + beam search」的完整方法（待验证 · active）
- [[automatic-prompt-optimization-c02]] 文本梯度 = Critic 写、Editor 改，因 prompt 离散不可微而借 LLM 模拟方向信号（待验证 · active）
- [[automatic-prompt-optimization-c03]] APO 选 beam search 的首要理由是评估成本，不是它最优（待验证 · active）
- [[automatic-prompt-optimization-c04]] 真正瓶颈是 reward 设计 + 评估噪声 + 数据量，不是选哪个框架（待验证 · active）
- [[automatic-prompt-optimization-c05]] APO 的 critic/editor 元提示词全部用 POML 写成——表示层与优化层正交互补（待验证 · active）
- [[automatic-prompt-optimization-c06]] APO 与 SkillOpt 结构性互补——先探索后精修的两段式管道，衔接接口就是一个文本文件（待验证 · active）
- [[automatic-prompt-optimization-c07]] 评估信号消费强度沿 APO→SFT→RL 阶梯逐级升高——前置评估投资越发不可省略（待验证 · active）
- [[automatic-prompt-optimization-c08]] APO 是成熟度阶梯 L2 的起点——迁移两前提：可量化 reward + 30~50 条数据起步（待验证 · active）
- [[automatic-prompt-optimization-c09]] 语感类主观评估的降噪三件套——pairwise 差分、BARS 锚定样例、受控改写实验（待验证 · active）
- [[automatic-prompt-optimization-c10]] reward=None 不是打分失败而是候选模板渲染崩了，危险片段的源头是 gradient model 的批评——输出端和输入端都要堵，加渲染护栏后坏候选几乎零成本（已验证 · active）
- [[automatic-prompt-optimization-c11]] 小数据集上被选出来的"历史最优分"系统性偏高——对带噪声的分数取最大值会把正向噪声选进来；提升幅度小于同一 prompt 重测的摆幅时，不能算赢（待验证 · active）
- [[automatic-prompt-optimization-c12]] 文本梯度会把 prompt 越改越详细，但详细不等于更好——批评的方向要对齐 grader 的评判口径，否则过度工程化反而掉分（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-lightning-c05]] 三级优化阶梯 APO → SFT → RL，SFT 是微调权重最便宜稳的入口（待验证 · active）
- [[agent-lightning-c06]] 0.3.1 内置算法只有 APO + VERL，SFT 走自定义算法扩展点（可用 · active）
- [[agent-lightning-c11]] dsh session log（单一事实源 + trajectory 视图）是真实工作负载轨迹采集的候选前端——APO→SFT→RL 阶梯最缺的一环（可用 · active）
- [[method-agnostic-c04]] 三级阶梯（APO→SFT→RL）共享同一份 reward，只是消费方式不同（待验证 · active）
- [[prompt-optimization-tool-selection-c03]] APO vs SkillOpt 场景选型有六行决策表——含"都不跑"判据 δ_remain ≤ δ_min（待验证 · active）
- [[recursive-self-improvement-c03]] APO、SkillOpt、RRSI 主体大多落在 L3——改进机制由人设计，方法名带 self-improvement 不能代替"运行时是否持久修改了改进机制"的检查（待验证 · active）
- [[rejection-sampling-finetuning-c02]] "算法"内核还是一行 sorted——与 APO 对称，区别只在下游消费（待验证 · active）
- [[skillopt-c06]] APO 摆动 vs SkillOpt 稳定源自三层机制叠加——门控只是最后一道闸，且门控不消灭噪声只换其表现形式（已验证 · active）
- [[skillopt-c07]] 机制稳 ≠ 效果赢——100 任务无污染配对对决：SkillOpt 增益未泛化（gate 过拟合 val）、APO 边缘胜出、任务天花板 soft ≤ +0.02（已验证 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[rejection-sampling-finetuning]]：[[rejection-sampling-finetuning-c02]]
- 本页 `contrasts` [[skillopt]]：[[automatic-prompt-optimization-c06]]、[[skillopt-c06]]、[[skillopt-c07]]
- 本页 `part-of` [[agent-lightning]]：[[agent-lightning-c05]]、[[agent-lightning-c06]]
- [[prompt-optimization-maturity-ladder]] `uses` 本页：[[automatic-prompt-optimization-c08]]
- [[prompt-optimization-tool-selection]] `uses` 本页：[[prompt-optimization-tool-selection-c03]]
- [[recursive-self-improvement]] `uses` 本页：[[recursive-self-improvement-c03]]
- [[rejection-sampling-finetuning]] `contrasts` 本页：[[rejection-sampling-finetuning-c02]]
- [[skillopt]] `contrasts` 本页：[[automatic-prompt-optimization-c06]]、[[skillopt-c06]]、[[skillopt-c07]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 3 条：修订 1（c05）、确认 2（c10 c12）
- 2026-11-24：/extract-knowledge 厚度补抽 [[Agent-Lightning系列01：用APO做Prompt-Tuning]]（此前只列在来源区，没有一条 Claim 以它为出处）——新增渲染崩溃来源、max-over-noise 虚高、详细不等于更好三条；"真正瓶颈"一条补上本文作为实证出处。

- 2026-06-24：从 Azure 实践三轮实跑提炼出"reward+噪声+数据量是真瓶颈"的工具无关教训。
- 2026-06-25：单开算法理论篇，厘清 APO≠beam search 的层级关系、文本梯度的 Critic→Editor 机制、beam search 在搜索谱系中的成本定位。
- 2026-07-14：从 POML 深解补充元提示词实现层证据——critic/editor 提示词全用 POML 写成，是 POML 目前最有分量的生产级落地；确立"表示层/优化层正交"的分工判断。
- 2026-07-16：从 SkillOpt 系列04 补充"探索/精修互补"视角——APO 在 video2frames 100 任务 faceoff 中边缘胜出 SkillOpt（自由改写方差大但探索强，摸到 +0.02 任务天花板），两段式管道与三个数算账方法成形（见 [[pre-run-three-number-accounting]]）。
- 2026-08-03：从 Evaluator→Reward 链路篇补充阶梯视角——APO 是评估信号消费强度最低一档（排序可纠正），噪声代价沿 SFT→RL 逐级不可逆。
- 2026-08-04：从成熟度阶梯前置篇补充"入口视角"——APO 是 L2 起点，迁移两前提与数据阈值成形（[[prompt-optimization-maturity-ladder]]）；从内容工程师篇补充主观评估降噪三件套（pairwise/BARS/受控改写）。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 8、待定 1

## 关联概念

- [[agent-lightning]] — `part-of` APO 是 agent-lightning `algorithm/` 槽位的内置算法（一等公民，v0.x 口径；v1.0 主线已移除），三级阶梯第一级
- [[rejection-sampling-finetuning]] — `contrasts` 同属 agent-lightning method-agnostic 阶梯，APO 用 reward 排序选 prompt（不动权重）、RAFT 用 reward 筛轨迹做微调（改权重），共享同一份 grader
- [[skillopt]] — `contrasts` 同为文本空间优化，但 APO 优化一次性 prompt、无优化器纪律；SkillOpt 优化持久 skill artifact 且带 validation gate/bounded LR/rejected buffer/slow-meta 四块纪律
- [[generation-evaluation-separation]] — `uses` Judge 打分与 Critic 诊断/生成分离，是生成-评估分离原则的体现
- [[reinforcement-learning]] — `contrasts` APO 把 reward 用于离线 prompt 搜索，RL 把 reward 当梯度信号进 policy gradient
- [[bitter-lesson]] — `implements` APO 是"用算力换 prompt 质量"的搜索方法，呼应算力终将胜出（候选）
- [[rl-infra-framework-selection]] — `constrains` 从 APO 升级到 RL 时，APO 摆动的根源（评估噪声）会原样带进 RL，选 agent-lightning 还是 rllm 之前先把 reward / eval 做稳

## 来源日记

- [[Prompt优化系列01：工具选型]] — reward/噪声/数据量是真瓶颈、工具对比
- [[Agent-Lightning系列04补充：APO算法深解]] — APO≠beam search、文本梯度 Critic→Editor、搜索策略谱系对比
- [[Agent-Lightning系列01：用APO做Prompt-Tuning]] — beam search 内核、三参数三阶段、实践踩坑与噪声复盘
- [[POML深度解析]] — APO 元提示词全用 POML 写成（critic/editor 变体文件）、PromptTemplate 三引擎、表示层/优化层正交
- [[SkillOpt系列04：APO与SkillOpt联合展望]] — 探索/精修结构性互补、两段式管道衔接、五份互斥切分、三个数判断式
- [[SkillOpt系列03：提示词调优实战]] — 100 任务配对对决 APO 边缘胜出、三层机制对比（自由改写+相对重排是摆动直接来源）
- [[从Evaluator到Reward-Function]] — 评估信号消费强度 APO→SFT→RL 阶梯、前置评估投资逐级不可省略
- [[Prompt优化系列02：成熟度阶梯]] — L2 迁移两前提、数据量阈值、降噪优先于扩量
- [[与AI相处之道系列02：内容工程师]] — 语感类主观评估降噪三件套（pairwise/BARS/受控改写实验）

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 automatic-prompt-optimization `part-of` prompt-optimization-tool-selection｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 706e2ab9
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 automatic-prompt-optimization `part-of` method-agnostic｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 28905b71
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[automatic-prompt-optimization]] `constrains` [[rl-infra-framework-selection]]｜—｜批准关系 [[automatic-prompt-optimization]] `constrains` [[rl-infra-framework-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 28905b71
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[automatic-prompt-optimization]] `contrasts` [[reinforcement-learning]]｜—｜批准关系 [[automatic-prompt-optimization]] `contrasts` [[reinforcement-learning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 28905b71
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 automatic-prompt-optimization `implements` bitter-lesson｜—｜改为候选 [[automatic-prompt-optimization]] `implements` [[bitter-lesson]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 b27a5a2f
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[automatic-prompt-optimization]] `uses` [[generation-evaluation-separation]]｜—｜批准关系 [[automatic-prompt-optimization]] `uses` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 b27a5a2f
