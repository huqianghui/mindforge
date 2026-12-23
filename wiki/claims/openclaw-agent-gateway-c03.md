---
title: "Channel、Peer、Session 是三个常混淆的不同概念"
id: openclaw-agent-gateway-c03
tags:
  - wiki
  - claim
---

### Claim: Channel、Peer、Session 是三个常混淆的不同概念
- **ID**：openclaw-agent-gateway-c03
- **关于**：[[openclaw-agent-gateway]]
- **来源**：[[OpenClaw架构解读]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[docs.openclaw.ai/tools/subagents/nesting](https://docs.openclaw.ai/tools/subagents/nesting)
  - 推断｜2026-04-13｜支持｜[[OpenClaw架构解读]]
- **复核**：2026-11-07 确认——依据：OpenClaw 官方文档 Nested sub-agents https://docs.openclaw.ai/tools/subagents/nesting ：Gateway 之外由 orchestrator agent 通过 sessions_spawn 编排

> Channel = 平台（Telegram, Slack），Peer = 通信端点身份，Session = 会话状态容器。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 734c7019
