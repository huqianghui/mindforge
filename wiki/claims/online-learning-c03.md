---
title: "行业选择 Harness-First，因为在线学习有三个致命问题"
id: online-learning-c03
tags:
  - wiki
  - claim
---

### Claim: 行业选择 Harness-First，因为在线学习有三个致命问题
- **ID**：online-learning-c03
- **关于**：[[online-learning]]、[[agent-harness]]
- **关于关系**：[[online-learning]] `contrasts` [[agent-harness]]
- **来源**：[[控制论相关概念澄清]]
- **首次出现**：2026-04-17
- **最近更新**：2026-06-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-17｜支持｜[[控制论相关概念澄清]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 在线学习的理想是「边用边学、持续进化」，但有三个致命问题：①**不稳定**（在线更新易发散，尤其 noisy reward 下）②**不可控**（reward/loss 噪声直接传导到参数更新）③**灾难性遗忘**（新数据覆盖旧能力）。所以行业现实路线是 `Harness-First > Offline Training > Online Learning > RL`——Layer 1 控制层可控、可解释、立刻见效。当前 LLM Agent 绝大多数只工作在 Layer 1（harness），偶尔触及 Layer 3（离线训练），极少涉及 Layer 2（在线学习）。这不是技术落后而是工程务实。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c63c8cc0
