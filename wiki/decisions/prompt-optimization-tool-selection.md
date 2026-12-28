---
title: "Prompt 优化工具选型——DSPy vs agent-lightning"
created: "2026-06-29"
updated: "2026-12-28"
tags:
  - wiki
  - decision
  - prompt-optimization
  - tool-selection
decision_status: "active"
related_concepts:
  - "[[agent-lightning]]"
  - "[[automatic-prompt-optimization]]"
  - "[[rejection-sampling-finetuning]]"
related_methods: []
---

# Prompt 优化工具选型——DSPy vs agent-lightning

## 背景

当目标是"为 agent 找最优 prompt"时，市面上工具众多（DSPy、TextGrad、AdalFlow、Promptolution、agent-lightning，以及 LangSmith/Humanloop 等平台级方案）。常见误判是：因为 agent-lightning 内置 APO（[[automatic-prompt-optimization]]）算法，就默认它是 prompt 调优的好选择。这个决策要厘清：纯 prompt 优化场景该选哪个，以及 agent-lightning 真正的差异化价值在哪。

## 选项分析

### 选项 A: DSPy（专做 prompt 优化的算法库）

- **优势**：最成熟、社区最大（Stanford 出品），"编程而非提示"声明式定义 pipeline，用 MIPROv2 / GEPA / BootstrapFewShot / COPRO 等优化器自动搜最优 prompt（BootstrapFinetune 也能把 prompt 程序蒸馏成权重），直接覆盖 classifier / RAG / agent loop，MIPROv2 工业界验证过。
- **劣势**：专注 prompt/few-shot 优化，不提供 RL 级 rollout 训练基础设施。
- **适用条件**：主要目标是 prompt 调优、寻找最优 prompt，且明确不碰模型权重微调。

### 选项 B: agent-lightning（0.x 是 method-agnostic 训练框架；v1.0 是基于 verl 的 RL 训练框架）

- **优势**：RL 级 rollout 基础设施（v1.0 用真实 agent harness 经代理训练、原生 Kubernetes）。0.x 版还是 method-agnostic（APO↔RL↔SFT 可换，共享同一份 reward/rollout），一套 grader 能从 prompt 调优复用到权重微调；v1.0 重写后已移除 APO（2026-12-28 复核）。
- **劣势**：只做 prompt 优化时，method-agnostic 和 RL rollout 这两个最大卖点完全用不上——等于付出"装一个偏 RL 训练框架"的复杂度，却拿不到它真正值钱的部分。
- **适用条件**：v1.0——确定要做 RL 训练；0.x——客户预期会从 prompt 调优走向权重微调，且接受停留在 0.x 来换"一套 reward / rollout 复用到多种优化方法"。

### 选项 C: TextGrad / AdalFlow（文本梯度专用）

- **优势**：TextGrad 与 APO 同一学术思想（LLM 当优化器、自然语言当梯度）但专做这件事，概念清晰；AdalFlow 把 TextGrad 那套统一进 PyTorch-like 框架、偏生产。
- **劣势**：TextGrad 研究级、工程化弱于 DSPy；AdalFlow 仍在上升期。
- **适用条件**：想要"文本梯度"那种和 APO 一模一样的直觉。

## 决策结论

- **选择**：只做 prompt 调优 → **DSPy**；预期将来要 RL 微调权重 → 先用 DSPy 调 prompt，需要 RL 时再上 **agent-lightning v1.0**；想用同一套 reward 从 APO 连贯过渡到 RL，只能用 agent-lightning 0.x（2026-12-28 复核：v1.0 已移除 APO）。
- **理由**：agent-lightning 的差异化价值是 method-agnostic + RL rollout 基础设施，纯 prompt 优化场景这两点用不上，应该用专门做 prompt optimization 的成熟工具（DSPy）。
- **放弃理由**：纯 prompt 场景选 agent-lightning = 承担 RL 训练框架的复杂度却不享受其价值；TextGrad/AdalFlow 思想对但工程成熟度不及 DSPy。
- **前提假设**：① 客户是否会走向权重微调，决定要不要用到 agent-lightning——永不微调则不需要它；v1.0 起它只管 RL 这一段，"提前押注、prompt 和 RL 共用一套"的理由只剩 0.x；② DSPy 的优化器对目标任务类型（agent loop）适配良好。

## 影响范围

- **受影响的概念**：[[automatic-prompt-optimization]]（APO 只是 agent-lightning 的一个算法槽位，不构成选它的理由）。
- **受影响的方法**：[[pre-run-three-number-accounting]]（"都不跑"判据由三个数判断式给出）。

## 验证状态

- **验证方式**：在真实任务上对比 DSPy 与 agent-lightning APO 的 prompt 优化效果与工程成本。
- **当前状态**：部分验证——agent-lightning APO 侧已三轮实跑（系列01），DSPy 侧未做对照实验。
- **验证证据**：三轮实跑得出的工具无关教训反而更关键：真正瓶颈是 reward 设计 + 评估噪声 + 数据量，不是选哪个框架（见下方 Claim）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[prompt-optimization-tool-selection-c01]] 纯 prompt 调优首选 DSPy（MIPROv2 / GEPA）；agent-lightning v1.0 已移除 APO、只做基于 verl 的 RL 训练，"一套 reward 同时走 prompt 优化和 RL"只在 0.x 分支成立（可用 · active）
- [[prompt-optimization-tool-selection-c03]] APO vs SkillOpt 场景选型有六行决策表——含"都不跑"判据 δ_remain ≤ δ_min（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[automatic-prompt-optimization-c04]] 真正瓶颈是 reward 设计 + 评估噪声 + 数据量，不是选哪个框架（待验证 · active）
- [[prompt-optimization-maturity-ladder-c02]] L1 与 L2 是流水线上下游而非竞品——bad case 从 L1 就开始攒（待验证 · active）

**说明本页关联的 Claim**

- [[agent-lightning]] `constrains` 本页：[[prompt-optimization-tool-selection-c01]]
- 本页 `uses` [[automatic-prompt-optimization]]：[[prompt-optimization-tool-selection-c03]]
- 本页 `uses` [[prompt-optimization-maturity-ladder]]：[[prompt-optimization-maturity-ladder-c02]]
- 本页 `uses` [[skillopt]]：[[prompt-optimization-tool-selection-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——修订 1（DSPy 首选确认更强；agent-lightning v1.0 已移除 APO，选项 B、选择与前提假设①同步；上次 2026-11-07 待定）；decision_status 不变
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1、长效 3

## 关联概念

- [[automatic-prompt-optimization]] — `uses` agent-lightning 的 APO 是本决策评估的候选算法之一，但 APO 内置不构成选 agent-lightning 的理由
- [[rejection-sampling-finetuning]] — `contrasts` "是否走向权重微调（SFT/RL）"是本决策的关键前提——若会，则 agent-lightning 的 method-agnostic 价值才兑现（候选）
- [[skillopt]] — `uses` APO 与 SkillOpt 的场景选型决策表

## 关联方法

- [[prompt-optimization-maturity-ladder]] — `uses` 选型前先判成熟度层级，L1 手动工具与 L2 数据闭环工具是上下游

## 来源

- [[Prompt优化系列01：工具选型]] — 决策结论、工具对比、典型场景路径、真瓶颈
- [[SkillOpt系列04：APO与SkillOpt联合展望]] — APO vs SkillOpt 六行场景选型决策表、"都不跑"判据、两条通用纪律
- [[Prompt优化系列02：成熟度阶梯]] — L0/L1/L2 前置分层、L1 与 L2 是上下游非竞品（2026-07-30）

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 prompt-optimization-tool-selection `constrains` agent-lightning｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 58c591bd
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 prompt-optimization-tool-selection `contrasts` rejection-sampling-finetuning｜—｜改为候选 [[prompt-optimization-tool-selection]] `contrasts` [[rejection-sampling-finetuning]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1780b382
