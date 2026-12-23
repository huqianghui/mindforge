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
- **最近更新**：2026-11-07
- **最近核实**：2026-07-19
- **等级**：可用
- **置信度**：0.75
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 官方文档｜2026-07-19｜支持｜[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)

> 每个 session 一个 VM 级隔离沙箱，带持久文件系统（`$HOME` 与 `/files`），闲置超时后回收算力（默认 15 分钟、可配置（Hosted agents 概念页写 2~60 分钟，语音 agent 页写 2~240 分钟，两处官方文档不一致）；30 天不活跃永久删除）、恢复时状态自动还原（scale-to-zero + 有状态恢复），没有 replica 数和 warm pool 可配。三种协议可同时暴露：`/responses`（OpenAI Responses 兼容，对话首选）、`/invocations`（任意 JSON 进出，适合 webhook、批处理、AG-UI 这类协议桥接）、`/invocations_ws`（全双工 WebSocket，实时语音等双向流）。协议库内置 OpenTelemetry，trace 进关联的 App Insights。Hosted 还可经 Toolbox MCP endpoint 使用 Foundry 托管工具（Web Search、File Search、Code Interpreter、AI Search、custom MCP、A2A）。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c269127c
