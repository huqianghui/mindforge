---
title: "Agent 本质上是一个循环，不是单次推理"
id: openclaw-agent-gateway-c01
tags:
  - wiki
  - claim
---

### Claim: Agent 本质上是一个循环，不是单次推理
- **ID**：openclaw-agent-gateway-c01
- **关于**：[[openclaw-agent-gateway]]
- **来源**：[[OpenClaw架构解读]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep wiki/Notes/paper 关键词，未见相反表述）；关键词 agent loop / stop_reason

> 模型通过 stop_reason 决定何时停止，工具调用是简单 dispatch table（name-to-function mapping）。这种简洁性常被框架抽象掩盖。
