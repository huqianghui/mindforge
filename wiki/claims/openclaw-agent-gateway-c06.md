---
title: "OpenClaw 支持 Persistent Agents 和 Sub-Agents 两种多 Agent 模式"
id: openclaw-agent-gateway-c06
tags:
  - wiki
  - claim
---

### Claim: OpenClaw 支持 Persistent Agents 和 Sub-Agents 两种多 Agent 模式
- **ID**：openclaw-agent-gateway-c06
- **关于**：[[openclaw-agent-gateway]]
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
  - 推断｜2026-05-07｜支持｜[[Hermes-Agent与OpenClaw对比]]
- **复核**：2026-11-07 确认——依据：OpenClaw 官方文档 Sub-agents https://docs.openclaw.ai/tools/subagents ：sessions_spawn 支持 thread 绑定会话与按需 sub-agent

> Persistent Agents：多个独立 Agent 绑定到不同 Channel，各自持久运行。Sub-Agents：从对话中按需 spawn 的后台 worker。两者可组合：Persistent Orchestrator + 按需 spawn Sub-Agents。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c9627ec9
