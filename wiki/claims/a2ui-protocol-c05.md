---
title: "A2UI 与传输无关，AG-UI 是最常见的承载——装了 AG-UI ≠ 有 A2UI Renderer，反之亦然"
id: a2ui-protocol-c05
tags:
  - wiki
  - claim
---

### Claim: A2UI 与传输无关，AG-UI 是最常见的承载——装了 AG-UI ≠ 有 A2UI Renderer，反之亦然
- **ID**：a2ui-protocol-c05
- **关于**：[[a2ui-protocol]]、[[ag-ui-protocol]]
- **关于关系**：[[a2ui-protocol]] `contrasts` [[ag-ui-protocol]]
- **来源**：[[A2UI协议解析]]
- **首次出现**：2026-10-20
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[A2UI协议解析]]
  - 规范｜2026-10-20｜支持｜[A2UI Concepts Overview](https://a2ui.org/concepts/overview)
  - 规范｜2026-12-27｜支持｜[A2UI Protocol v1.0](https://a2ui.org/specification/v1.0-a2ui/)｜Transport bindings：A2UI 与传输无关，AG-UI 是“standard transport binding”，另有 A2A 扩展；Transport Interaction Patterns 写明请求响应与双向流两类通道都可承载；action 由 renderer 回传给 agent
  - 规范｜2026-12-27｜支持｜[A2UI v1.0 MCP Extension](https://a2ui.org/specification/v1.0-mcp-extension-specification/)｜MCP 绑定随 v1.0 发布
- **复核**：2026-12-27 修订（细节）——依据：[A2UI Protocol v1.0](https://a2ui.org/specification/v1.0-a2ui/)；REST、WebSocket/SSE 的状态按 v1.0 更新，判断不变

> 传输状态：A2A（扩展，稳定）、AG-UI（稳定，CopilotKit 自动把 A2UI 消息转成 AG-UI 事件）、MCP（v1.0 定义了绑定）、也可以走 HTTP POST 这类请求响应通道或 WebSocket、gRPC、SSE 这类双向流通道（v1.0 规范把两类都写成可用的交互模式）。常见误解"A2UI 只管 Agent→UI、AG-UI 管 UI→Agent"不准确：A2UI 自己就定义了 action 回传。两个易混边界：AG-UI 的 Tool Call 事件只是把调用过程**展示**给前端，≠ MCP；AG-UI 的应用状态 ≠ A2UI 的 Data Model，不要默认完全同步。类比：A2UI 类似 HTML，Renderer 类似浏览器，AG-UI 是面向 Agent 应用的事件通信协议。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.7→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 949c5979
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 修订（细节）——依据：[A2UI Protocol v1…；新增证据 规范/支持、规范/支持；引文改写｜状态 stale→active｜修订（细节）：按官方规范与文档复核（2026-12-27）｜校验 863ad1a7
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 a2ui-protocol `contrasts` ag-ui-protoco…→a2ui-protocol `contrasts` ag-ui-protocol｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 cb4a9a13
