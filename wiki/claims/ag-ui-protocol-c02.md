---
title: "三层设计——协议 / 传输（有意不绑定）/ SDK；关心 Client 而非 View Library"
id: ag-ui-protocol-c02
tags:
  - wiki
  - claim
---

### Claim: 三层设计——协议 / 传输（有意不绑定）/ SDK；关心 Client 而非 View Library
- **ID**：ag-ui-protocol-c02
- **关于**：[[ag-ui-protocol]]
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：AG-UI README 的 Clients 表：CopilotKit、Terminal、Slack/Teams 渠道、React Native，与「Client 是能接收事件的系统，React 只是实现技术」一致 https://github.com/ag-ui-protocol/ag-ui

> 类比 gRPC 的位置：HTTP/WebSocket/SSE 是传输层，AG-UI 是应用层协议，`@ag-ui/client` 是 SDK，React/Vue 是 UI 框架。官方集成列表没有 React/Vue 不是遗漏而是设计：AG-UI 标准化的链路是 Agent Runtime → Client → UI，真正的 Client 是 CopilotKit、VSCode 扩展、Slack App、CLI 这类"能接收展示并响应 AG-UI Event 的系统"，React 只是 Client 的实现技术。浏览器根本不知道 AG-UI 存在——就像它不知道 MCP 一样。
