---
title: "Voice Agent 本质也是一种 UI——interrupt/partial transcript/barge-in 可放进 AG-UI Event Flow"
id: ag-ui-protocol-c04
tags:
  - wiki
  - claim
---

### Claim: Voice Agent 本质也是一种 UI——interrupt/partial transcript/barge-in 可放进 AG-UI Event Flow
- **ID**：ag-ui-protocol-c04
- **关于**：[[ag-ui-protocol]]
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-29
- **最近核实**：2026-11-29
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-29｜支持｜[What is Microsoft Foundry Agent Service?](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)
  - 官方文档｜2026-11-29｜支持｜[Hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)
  - 官方文档｜2026-11-29｜支持｜[Agent Framework AG-UI 入门](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/ui/ag-ui/getting-started)
  - 推断｜2026-07-30｜支持｜[[AG-UI协议解析]]
- **复核**：2026-11-29 确认——依据：[What is Microsoft Foundry Agent Service?](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 仍把 hosted agent 适用场景写成"custom protocols (webhooks, voice, AG-UI)"；[Hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents) 协议表把 AG-UI 归入 Invocations（raw SSE），实时语音归入 Invocations（WebSocket）——两者同属 Invocations、传输不同，复用的是事件模型而非同一条连接；[Agent Framework AG-UI 入门](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/ui/ag-ui/getting-started) 确认 MAF 支持 AG-UI

> Foundry 文档把 AG-UI 与 voice、webhook 并列为 "custom protocols"，因为它们都是 Agent 对外交互方式而非内部推理机制。Voice UI 需要的事件（interrupt、partial transcript、speaking started/stopped、barge-in）与 AG-UI 的事件流模型同构。Hosted Agent 输出 AG-UI Event 后，React/Blazor/移动端/Voice UI 可复用同一条事件流——Microsoft Agent Framework 已宣布支持 AG-UI。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 048f363c
