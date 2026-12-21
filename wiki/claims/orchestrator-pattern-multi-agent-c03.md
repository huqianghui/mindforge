---
title: "sessions_spawn 是非阻塞调用，立即返回 accepted 状态"
id: orchestrator-pattern-multi-agent-c03
tags:
  - wiki
  - claim
---

### Claim: sessions_spawn 是非阻塞调用，立即返回 accepted 状态
- **ID**：orchestrator-pattern-multi-agent-c03
- **关于**：[[orchestrator-pattern-multi-agent]]
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：OpenClaw 官方 Sub-agents 文档 https://docs.openclaw.ai/tools/subagents 说明 sub-agent 是后台运行并向请求方 announce 结果；参数教程 https://www.stanza.dev/courses/openclaw-automation/sub-agents/openclaw-automation-sessions-spawn 说明立即返回（第三方，仅作线索；accepted 字面值未核）

> `sessions_spawn` 始终非阻塞，返回 `{ status: "accepted", runId, childSessionKey }`。Orchestrator 通过 sessions_list 监控和 sessions_result 收集结果。这种设计使编排者可以发出多个并行 spawn 而不必等待。
