---
title: "任务完成花费 = 模型调用 + 人工验证 + (1 − 成功率) × 错误成本；token 价格只影响第一项"
id: cost-per-task-c01
tags:
  - wiki
  - claim
---

### Claim: 任务完成花费 = 模型调用 + 人工验证 + (1 − 成功率) × 错误成本；token 价格只影响第一项
- **ID**：cost-per-task-c01
- **关于**：[[cost-per-task]]
- **来源**：[[FinOps系列01：从token价格到任务花费]]
- **首次出现**：2026-09-25
- **最近更新**：2026-09-28
- **置信度**：0.75
- **状态**：active

> 三项分别是：模型调用成本（token×单价 + 工具/检索/外部 API，传统 AI FinOps 唯一盯住的一项）、人工验证成本（不随 token 降价下降，只随任务可验证性变化）、错误成本期望值（由任务性质决定，可逆≈0，不可逆可能远大于前两项之和）。右栏任务 95% 成功率听起来不低，但对报税/数据录入意味着人仍要复核 100%（不知道哪 5% 错），第二项不降反升。Agentic Engineering 文观察到的"过度节省 token 导致 agent 质量下降触发更多重试反而更贵"，用此公式看是"压第一项压过头，第三项涨回来"。供给方口径来源：OpenAI CFO 2026-07-31 原话 "not simply … lower token prices … measure our progress by how much useful work it makes possible"。（讨论整理 + 官方博文核订）
