---
title: "迁移两前提——可量化 reward + 数据过阈值（<10 留 L1 / 30-50 可试 / 100+ 稳定）"
id: prompt-optimization-maturity-ladder-c03
tags:
  - wiki
  - claim
---

### Claim: 迁移两前提——可量化 reward + 数据过阈值（<10 留 L1 / 30-50 可试 / 100+ 稳定）
- **ID**：prompt-optimization-maturity-ladder-c03
- **关于**：[[prompt-optimization-maturity-ladder]]
- **来源**：[[Prompt优化系列02：成熟度阶梯]]
- **首次出现**：2026-07-30
- **最近更新**：2026-08-04
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 APO/SkillOpt/成熟度（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 前提一：任务有可量化成功标准（精确匹配、通过率、结构化字段命中、LLM-judge 加多数投票等）；前提二：数据量——< 10 条留在 L1（自动优化会过拟合）；30~50 条可开始尝试但必须降噪（多次采样取均值、train/val 分开）；100+ 条进入稳定区间。**降噪优先于扩量**：50 条 × 3 次采样取均值往往比 150 条 × 1 次更能稳定优化方向——评估噪声是 L2 摆动的第一大不稳定源，对 APO 和后续 RL 都成立。
