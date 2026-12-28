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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-05-07｜支持｜[[Hermes-Agent与OpenClaw对比]]
  - 官方文档｜2026-12-28｜支持｜[OpenClaw Sub-agents](https://docs.openclaw.ai/tools/subagents)｜agent 用 sessions_spawn 启动后台子 agent，完成结果以内部事件推回父会话，由父 / 请求者 agent 决定是否向用户更新；文档专设一页给 building an orchestrator（depth caps、announce chain）
  - 官方文档｜2026-12-28｜限定｜[OpenClaw Configuration — sessions and subagents](https://docs.openclaw.ai/gateway/config-tools/sessions-and-subagents)｜Gateway 侧执行 allowAgents、maxConcurrent（默认每会话 8）、maxChildrenPerAgent（默认 5）、runTimeoutSeconds；Gateway 保留子 agent 与请求轮次的关联——不是纯通讯层
- **复核**：2026-12-28 修订——依据：[OpenClaw Sub-agents](https://docs.openclaw.ai/tools/subagents)、[OpenClaw Configuration — sessions and subagents](https://docs.openclaw.ai/gateway/config-tools/sessions-and-subagents)

> 任务分解与调度决策都在编排 agent：用户指定的 Orchestrator Agent（一个普通 agent 会话）通过 sessions_spawn 启动子 agent，子 agent 完成后结果推回父会话，由父 agent 汇总并决定是否向用户更新。Gateway 负责消息路由、会话登记，并在 spawn 时执行可调用的 agent 清单、并发与子 agent 数上限、超时（2026-12-28 复核：原写"纯通讯层、不做任何调度"，Gateway 其实执行这些约束；原写"一个普通 Node"，OpenClaw 的 Node 是接入的设备）。来源：OpenClaw 官方 Sub-agents 文档 + Meta Intelligence 技术分析。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4e23bc46
- 2026-12-28 11:33｜/revalidate｜最近更新 2026-05-07→2026-12-28；复核 2026-11-07 待定——依据：官方 sub-agent 与 nestin…→2026-12-28 修订——依据：[OpenClaw Sub-agents]…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：编排决策在 agent 一侧由官方文档确认；Gateway 并非纯通讯层，还执行可调用 agent 清单、并发与子 agent 数上限、超时；编排者是 agent 会话不是 Node｜校验 4b851b23
