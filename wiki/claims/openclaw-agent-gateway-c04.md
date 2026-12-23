---
title: "OpenClaw 多 Agent 协作采用 Orchestrator Pattern，Gateway 不参与编排"
id: openclaw-agent-gateway-c04
tags:
  - wiki
  - claim
---

### Claim: OpenClaw 多 Agent 协作采用 Orchestrator Pattern，Gateway 不参与编排
- **ID**：openclaw-agent-gateway-c04
- **关于**：[[openclaw-agent-gateway]]、[[orchestrator-pattern-multi-agent]]
- **关于关系**：[[orchestrator-pattern-multi-agent]] `implements` [[openclaw-agent-gateway]]
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[docs.openclaw.ai/tools/subagents/nesting](https://docs.openclaw.ai/tools/subagents/nesting)
  - 推断｜2026-05-07｜支持｜[[Hermes-Agent与OpenClaw对比]]
- **复核**：2026-11-07 确认——依据：OpenClaw 官方文档 https://docs.openclaw.ai/tools/subagents/nesting ：orchestrator 通过 sessions_spawn 派生子 agent

> Gateway 是纯通讯层（消息路由 + 心跳 + WebSocket API），不做任务编排。多 Agent 编排由用户指定的 Orchestrator Agent（一个普通 Node）通过 sessions_spawn 工具实现分层委托。来源：OpenClaw 官方 Sub-agents 文档。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0114a46b
