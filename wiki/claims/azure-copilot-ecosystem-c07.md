---
title: "AG-UI 是 Foundry \"custom protocols\" 之一——Microsoft Agent Framework 已宣布支持"
id: azure-copilot-ecosystem-c07
tags:
  - wiki
  - claim
---

### Claim: AG-UI 是 Foundry "custom protocols" 之一——Microsoft Agent Framework 已宣布支持
- **ID**：azure-copilot-ecosystem-c07
- **关于**：[[azure-copilot-ecosystem]]、[[ag-ui-protocol]]
- **关于关系**：[[ag-ui-protocol]] `part-of` [[azure-copilot-ecosystem]]
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)
  - 官方文档｜2026-11-07｜支持｜[Hosting Agent Framework applications](https://learn.microsoft.com/en-us/agent-framework/hosting)
  - 推断｜2026-07-30｜支持｜[[AG-UI协议解析]]
- **复核**：2026-11-07 确认——依据：[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)（AG-UI 列为 Invocations 协议用例）、[Hosting Agent Framework applications](https://learn.microsoft.com/en-us/agent-framework/hosting)

> Foundry 文档把 AG-UI 与 voice、webhook 并列为 "custom protocols"——它们都是 Agent 对外交互方式而非内部推理机制。Microsoft Agent Framework 已宣布支持 AG-UI：Hosted Agent 输出 AG-UI Event 后，React/Blazor/移动端/Voice UI 可复用同一条事件流。这把微软 Agent 生态的协议面从"向下"（MCP 连工具）补齐到"向上"（AG-UI 连 UI），见 [[ag-ui-protocol]]。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 21a1c343
