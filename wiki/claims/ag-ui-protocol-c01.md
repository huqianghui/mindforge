---
title: "三大协议分工——MCP 向下连工具、A2A 横向连 Agent、AG-UI 向上连 UI"
id: ag-ui-protocol-c01
tags:
  - wiki
  - claim
---

### Claim: 三大协议分工——MCP 向下连工具、A2A 横向连 Agent、AG-UI 向上连 UI
- **ID**：ag-ui-protocol-c01
- **关于**：[[ag-ui-protocol]]、[[a2a-protocol]]、[[model-context-protocol]]
- **关于关系**：[[ag-ui-protocol]] `contrasts` [[a2a-protocol]]；[[a2a-protocol]] `contrasts` [[ag-ui-protocol]]；[[ag-ui-protocol]] `contrasts` [[model-context-protocol]]
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-22
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[AG-UI Overview](https://docs.ag-ui.com/introduction)：官方三层表——Agent↔User 为 AG-UI、Agent↔Tools & Data 为 MCP、Agent↔Agent 为 A2A

> 官方定位图：User —AG-UI— Agent Runtime —MCP— Tools/Data，—A2A— Other Agents。AG-UI 不是 Agent Framework 也不是 UI 框架，与 MCP、A2A 一样是协议规范（Specification）。与传统 REST 的本质区别：整个交互是双向事件流（RunStarted → MessageDelta → ToolCallStarted → RenderApprovalCard → UserAction(Confirm) → ContinueRun → FinalMessage），而非一次 HTTP Response。
