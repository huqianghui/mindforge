---
title: "分层依据是评估信号的成熟度，不是改写算法——核心差异在\"回路由谁闭合\""
id: prompt-optimization-maturity-ladder-c01
tags:
  - wiki
  - claim
---

### Claim: 分层依据是评估信号的成熟度，不是改写算法——核心差异在"回路由谁闭合"
- **ID**：prompt-optimization-maturity-ladder-c01
- **关于**：[[prompt-optimization-maturity-ladder]]
- **来源**：[[Prompt优化系列02：成熟度阶梯]]
- **首次出现**：2026-07-30
- **最近更新**：2026-08-04
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 APO/SkillOpt/成熟度（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> L0 无评估（人改人看）、L1 主观评估（LLM 按 rubric 打分，人看结果决定是否迭代——人闭合回路）、L2 客观评估（数据集 reward，算法自动"评分→筛选→再生成"——算法闭合回路）。L1 的评估是拿几条试跑样本得到"定性方向信号"，不是统计上可靠的度量：噪声大（同 prompt 多次评分摆动）、有系统性偏见（judge 偏爱更长更结构化的输出）、覆盖不了输入分布。"人闭合 vs 算法闭合"是 L1/L2 的本质分界。
