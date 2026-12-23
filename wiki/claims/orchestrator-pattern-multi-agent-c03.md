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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[docs.openclaw.ai/tools/subagents](https://docs.openclaw.ai/tools/subagents)
  - 第三方文章｜2026-11-07｜支持｜[stanza.dev/courses/openclaw-automation/sub-agents/](https://www.stanza.dev/courses/openclaw-automation/sub-agents/openclaw-automation-sessions-spawn)
  - 推断｜2026-05-07｜支持｜[[Hermes-Agent与OpenClaw对比]]
- **复核**：2026-11-07 确认——依据：依据：OpenClaw 官方 Sub-agents 文档 https://docs.openclaw.ai/tools/subagents 说明 sub-agent 是后台运行并向请求方 announce 结果；参数教程 https://www.stanza.dev/courses/openclaw-automation/sub-agents/openclaw-automation-sessions-spawn 说明立即返回（第三方，仅作线索；accepted 字面值未核）

> `sessions_spawn` 始终非阻塞，返回 `{ status: "accepted", runId, childSessionKey }`。Orchestrator 通过 sessions_list 监控和 sessions_result 收集结果。这种设计使编排者可以发出多个并行 spawn 而不必等待。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、第三方文章/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ce13f2b5
