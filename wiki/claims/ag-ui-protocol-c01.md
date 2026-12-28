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
- **关于关系**：[[a2a-protocol]] `contrasts` [[ag-ui-protocol]]；[[ag-ui-protocol]] `contrasts` [[model-context-protocol]]
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[AG-UI Overview](https://docs.ag-ui.com/introduction)
  - 推断｜2026-07-30｜支持｜[[AG-UI协议解析]]
- **复核**：2026-11-22 确认——依据：[AG-UI Overview](https://docs.ag-ui.com/introduction)：官方三层表——Agent↔User 为 AG-UI、Agent↔Tools & Data 为 MCP、Agent↔Agent 为 A2A

> 官方定位图：User —AG-UI— Agent Runtime —MCP— Tools/Data，—A2A— Other Agents。AG-UI 不是 Agent Framework 也不是 UI 框架，与 MCP、A2A 一样是协议规范（Specification）。与传统 REST 的本质区别：整个交互是双向事件流（RunStarted → MessageDelta → ToolCallStarted → RenderApprovalCard → UserAction(Confirm) → ContinueRun → FinalMessage），而非一次 HTTP Response。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→理论与方法；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 569b8315
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 ag-ui-protocol `contrasts` a2a-protocol…→a2a-protocol `contrasts` ag-ui-protocol…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 7d37bdc1
