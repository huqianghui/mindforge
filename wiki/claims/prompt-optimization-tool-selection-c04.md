---
title: "选型前先判成熟度层级——L1 手动工具与 L2 数据闭环工具是上下游而非竞品"
id: prompt-optimization-tool-selection-c04
tags:
  - wiki
  - claim
---

### Claim: 选型前先判成熟度层级——L1 手动工具与 L2 数据闭环工具是上下游而非竞品
- **ID**：prompt-optimization-tool-selection-c04
- **关于**：[[prompt-optimization-tool-selection]]、[[prompt-optimization-maturity-ladder]]
- **关于关系**：[[prompt-optimization-tool-selection]] `uses` [[prompt-optimization-maturity-ladder]]
- **来源**：[[Prompt优化系列02：成熟度阶梯]]
- **首次出现**：2026-07-30
- **最近更新**：2026-08-04
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 APO/SkillOpt/成熟度（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 本决策的所有选项（DSPy/TextGrad/AdalFlow/agent-lightning）都是 L2 数据闭环层工具，隐含前提是已具备可量化 reward + 足量评估数据。成熟度阶梯（见 [[prompt-optimization-maturity-ladder]]）指出更早的分叉：L1 的 prompt-optimizer 类工具（模板改写 + LLM-judge，人闭合回路）与 L2 工具不是竞品而是上下游——L1 阶段人工迭代攒下的 bad case 正是 L2 评估集的种子。数据 < 10 条或任务纯品味类 → 停在 L1，选型问题根本不成立；30~50 条可试 L2（必须降噪）。这给本决策补了一道前置门：先判层级，再谈框架。
