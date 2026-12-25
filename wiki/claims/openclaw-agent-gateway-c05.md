---
title: "单个 Agent Node 内可通过 sessions_spawn 包含多个 Sub-Agent（嵌套最深 5 层）"
id: openclaw-agent-gateway-c05
tags:
  - wiki
  - claim
---

### Claim: 单个 Agent Node 内可通过 sessions_spawn 包含多个 Sub-Agent（嵌套最深 5 层）
- **ID**：openclaw-agent-gateway-c05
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
- **复核**：2026-11-07 修订——依据：OpenClaw 官方文档 https://docs.openclaw.ai/tools/subagents/nesting

> **修订说明（2026-11-07 修订）**：maxSpawnDepth 默认已是 5（范围 1-5），非原文的 1；maxChildrenPerAgent 默认 5（范围 1-20），maxConcurrent 默认 8 且是每个派生会话的并发。正文把「默认 1 / 设 2 启用」改为「默认 5，可调 1-5」；「全局并发上限 8」改为「每个派生会话 8」
>
> 以下为原记录：
> Sub-Agent 是从 parent session 衍生的后台 worker，独立上下文和工具权限。maxSpawnDepth 默认 1（无嵌套），设为 2 即启用 Orchestrator Pattern。每 session 最多 5 个活跃子 Agent，全局并发上限 8。Sub-Agent 间逻辑隔离（独立 workspace、memory、skills、auth）。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c47bd8e4
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 d9db61e9
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→orchestrator-pattern-multi-agent `imple…｜不变｜边 Claim 归位：论断说明 [[orchestrator-pattern-multi-agent]] `implements` [[openclaw-agent-gateway]]（2026-12-25 用户确认按预判写回）｜校验 197c74b0
