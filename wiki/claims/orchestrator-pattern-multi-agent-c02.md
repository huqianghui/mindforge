---
title: "OpenClaw 支持嵌套 Sub-Agent（默认最深 5 层，可用 maxSpawnDepth 收紧）"
id: orchestrator-pattern-multi-agent-c02
tags:
  - wiki
  - claim
---

### Claim: OpenClaw 支持嵌套 Sub-Agent（默认最深 5 层，可用 maxSpawnDepth 收紧）
- **ID**：orchestrator-pattern-multi-agent-c02
- **关于**：[[orchestrator-pattern-multi-agent]]、[[openclaw-agent-gateway]]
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
- **复核**：2026-11-07 修订——依据：依据：OpenClaw 官方文档 Nested sub-agents https://docs.openclaw.ai/tools/subagents/nesting （extract 原文）：默认深度边界为 5，depth 1 起默认即 orchestrator，maxSpawnDepth 可配置，每个会话 maxChildrenPerAgent 默认 5

> **修订说明（2026-11-07 修订）**：“最深 5 层”与当前默认边界一致；但“推荐 2 层”只对应最初 changelog 里的 maxSpawnDepth: 2 示例，现行文档没有这条推荐。
>
> 以下为原记录：
> maxSpawnDepth 范围 1-5，默认 1（不允许嵌套）。设为 2 时 Orchestrator 获得 sessions_spawn 权限可 spawn worker。Depth 2 的 leaf worker 无 session 工具，不能再 spawn。每 session 最多 5 个活跃子 Agent（maxChildrenPerAgent），全局并发上限默认 8。来源：OpenClaw 官方文档 docs.openclaw.ai/tools/subagents。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2868218f
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 f218d187
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→orchestrator-pattern-multi-agent `imple…｜不变｜边 Claim 归位：论断说明 [[orchestrator-pattern-multi-agent]] `implements` [[openclaw-agent-gateway]]（2026-12-25 用户确认按预判写回）｜校验 a5c1c433
