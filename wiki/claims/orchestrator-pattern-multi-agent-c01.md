---
title: "OpenClaw Gateway 不参与任务编排，编排完全由 Orchestrator Agent 负责"
id: orchestrator-pattern-multi-agent-c01
tags:
  - wiki
  - claim
---

### Claim: OpenClaw Gateway 不参与任务编排，编排完全由 Orchestrator Agent 负责
- **ID**：orchestrator-pattern-multi-agent-c01
- **关于**：[[orchestrator-pattern-multi-agent]]、[[openclaw-agent-gateway]]
- **关于关系**：[[orchestrator-pattern-multi-agent]] `implements` [[openclaw-agent-gateway]]
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-05-07
- **置信度**：0.8
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：官方 sub-agent 与 nesting 文档只描述 agent 侧编排，没有直接论述 Gateway 是否参与编排，本轮查不到能下结论的原文

> Gateway 是纯通讯层（消息路由 + 心跳 + WebSocket），不做任何任务分解或调度决策。编排逻辑由用户指定的 Orchestrator Agent（一个普通 Node）通过 sessions_spawn 工具实现。来源：OpenClaw 官方 Sub-agents 文档 + Meta Intelligence 技术分析。
