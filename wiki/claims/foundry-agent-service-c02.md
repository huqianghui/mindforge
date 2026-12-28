---
title: "Hosted Agent 的运行模型是\"每 session 一个 VM 级沙箱 + 三种调用协议\"——Responses 是厚封装（平台托管对话历史），Invocations 是薄封装（直接交出沙箱句柄）"
id: foundry-agent-service-c02
tags:
  - wiki
  - claim
---

### Claim: Hosted Agent 的运行模型是"每 session 一个 VM 级沙箱 + 三种调用协议"——Responses 是厚封装（平台托管对话历史），Invocations 是薄封装（直接交出沙箱句柄）
- **ID**：foundry-agent-service-c02
- **关于**：[[foundry-agent-service]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 官方文档｜2026-07-19｜支持｜[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)
  - 官方文档｜2026-12-28｜支持｜[Hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)｜per-session VM 隔离沙箱；空闲超时 2 到 240 分钟、默认 15；30 天不活跃删除；无 replica 与 warm pool
  - 官方文档｜2026-12-28｜限定｜[Hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)｜除 Responses、Invocations、Invocations(WebSocket) 外还有 Activity 与 A2A passthrough（预览）
- **复核**：2026-12-28 修订——依据：[Hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)

> 每个 session 一个 VM 级隔离沙箱，带持久文件系统（`$HOME` 与 `/files`），闲置超时后回收算力（默认 15 分钟、可配置 2 到 240 分钟；30 天不活跃永久删除）、恢复时状态自动还原（scale-to-zero + 有状态恢复），没有 replica 数和 warm pool 可配。三种主要协议可同时暴露（另有 Activity 协议对接 Teams / M365，A2A passthrough 为预览）：`/responses`（OpenAI Responses 兼容，对话首选）、`/invocations`（任意 JSON 进出，适合 webhook、批处理、AG-UI 这类协议桥接）、`/invocations_ws`（全双工 WebSocket，实时语音等双向流）。协议库内置 OpenTelemetry，trace 进关联的 App Insights。Hosted 还可经 Toolbox MCP endpoint 使用 Foundry 托管工具（Web Search、Code Interpreter、Foundry IQ（AI Search）、OpenAPI、MCP、A2A、Skills 等）。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c269127c
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-11-07→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Hosted agents](https…；新增证据 官方文档/支持、官方文档/限定；引文改写｜状态 stale→active｜修订：VM 级沙箱、$HOME 与 /files、scale-to-zero、30 天删除、无 replica 与 warm pool、Responses 平台托管历史 / Invocations 自管状态、Toolbox MCP endpoint 全部核到；空闲时长两处官方文档的不一致已消除（现为 2 到 240 分钟、默认 15）；协议不再只有三种（新增 Activity、A2A passthrough 预览）。｜校验 3d5b0168
