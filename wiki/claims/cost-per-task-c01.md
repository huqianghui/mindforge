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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-25｜支持｜[[FinOps系列01：从token价格到任务花费]]
  - 官方文档｜2026-12-28｜支持｜[Building abundant intelligence](https://openai.com/index/building-abundant-intelligence)｜"The right measure is the cost of a successful outcome, including the time, retries, oversight, and errors required to get there."
  - 第三方文章｜2026-12-28｜支持｜[Axios：OpenAI's CFO pitches a new way to measure AI's value](https://www.axios.com/2026/07/17/openai-ai-costs-roi-metrics)｜Friar 提出"完整任务成本含重试与人工复核，而非只看 token 价格"
- **复核**：2026-12-28 确认——依据：[Building abundant intelligence](https://openai.com/index/building-abundant-intelligence)、[Axios：OpenAI's CFO pitches a new way to measure AI's value](https://www.axios.com/2026/07/17/openai-ai-costs-roi-metrics)

> 三项分别是：模型调用成本（token×单价 + 工具/检索/外部 API，传统 AI FinOps 唯一盯住的一项）、人工验证成本（不随 token 降价下降，只随任务可验证性变化）、错误成本期望值（由任务性质决定，可逆≈0，不可逆可能远大于前两项之和）。右栏任务 95% 成功率听起来不低，但对报税/数据录入意味着人仍要复核 100%（不知道哪 5% 错），第二项不降反升。Agentic Engineering 文观察到的"过度节省 token 导致 agent 质量下降触发更多重试反而更贵"，用此公式看是"压第一项压过头，第三项涨回来"。供给方口径来源：OpenAI CFO 2026-07-31 原话 "not simply … lower token prices … measure our progress by how much useful work it makes possible"。（讨论整理 + 官方博文核订）

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ddd155a6
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-09-28→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[Building abundant in…；新增证据 官方文档/支持、第三方文章/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：公式本身是自己的推导；唯一的外部事实是 OpenAI 的措辞，原文核到且与引文一致（日期细节未能在页面上核到）。｜校验 2cd8fe4f
