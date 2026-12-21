---
title: "级联失败是 Harness Engineering 出现的核心驱动力"
id: cascaded-pipeline-c03
tags:
  - wiki
  - claim
---

### Claim: 级联失败是 Harness Engineering 出现的核心驱动力
- **ID**：cascaded-pipeline-c03
- **关于**：[[cascaded-pipeline]]、[[agent-harness]]、[[harness-engineering]]
- **关于关系**：[[cascaded-pipeline]] `grounds` [[harness-engineering]]
- **来源**：[[Vibe-Coding系列01：Harness-Engineering的来龙去脉|Vibe Coding系列01]]
- **首次出现**：2026-04-02
- **最近更新**：2026-04-17
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：0.95^10 级联失败 Harness；算术成立

> 单步 95% 成功率在 10 步串联后只剩 60%（0.95^10 ≈ 0.60）。级联失败不仅是语音架构的问题，也是所有多步 Agent 系统的通用挑战。
