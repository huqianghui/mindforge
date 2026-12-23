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
- **关于关系**：[[a2ui-protocol]] `contrasts` [[ag-ui-protocol]]；[[ag-ui-protocol]] `contrasts` [[a2ui-protocol]]
- **来源**：[[A2UI协议解析]]
- **首次出现**：2026-10-20
- **最近更新**：2026-10-24
- **最近核实**：2026-10-20
- **等级**：可用
- **置信度**：0.75
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[A2UI协议解析]]
  - 规范｜2026-10-20｜支持｜[A2UI Concepts Overview](https://a2ui.org/concepts/overview)

> 传输状态：A2A（扩展，稳定）、AG-UI（稳定，CopilotKit 自动把 A2UI 消息转成 AG-UI 事件）、MCP（v1.0 定义了绑定）、REST（规划中）、WebSocket/SSE（提案）。常见误解"A2UI 只管 Agent→UI、AG-UI 管 UI→Agent"不准确：A2UI 自己就定义了 action 回传。两个易混边界：AG-UI 的 Tool Call 事件只是把调用过程**展示**给前端，≠ MCP；AG-UI 的应用状态 ≠ A2UI 的 Data Model，不要默认完全同步。类比：A2UI 类似 HTML，Renderer 类似浏览器，AG-UI 是面向 Agent 应用的事件通信协议。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.7→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 949c5979
