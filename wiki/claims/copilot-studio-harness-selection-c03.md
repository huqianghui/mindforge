---
title: "\"能否被应用同步调用\"对所有 harness 都是否（2026-10 实测四种）——这一维不再区分选项，只决定集成方式（workflow 异步中转，或让人直接用 agent）"
id: copilot-studio-harness-selection-c03
tags:
  - wiki
  - claim
---

### Claim: "能否被应用同步调用"对所有 harness 都是否（2026-10 实测四种）——这一维不再区分选项，只决定集成方式（workflow 异步中转，或让人直接用 agent）
- **ID**：copilot-studio-harness-selection-c03
- **关于**：[[copilot-studio-harness-selection]]、[[agent-harness]]
- **关于关系**：[[copilot-studio-harness-selection]] `uses` [[agent-harness]]；[[agent-harness]] `uses` [[copilot-studio-harness-selection]]
- **来源**：[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]、[[Copilot-Studio系列07：如何确认是Agent在回答]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
- **首次出现**：2026-10-28
- **最近更新**：2026-10-29
- **置信度**：0.8
- **状态**：active

> 最初 CS03 判为"要被应用程序化调用只能选 Standard"，10-28 复测推翻：Standard 的 Connector 动作要求回调地址、草稿 agent 被 CORS 拦下；Standard 与 Copilot Chat 发布后经 Work IQ 传 `agentId` 都被忽略；GitHub Copilot harness 三层堵死；Customer Conversation 渠道被 CSP 挡住（推断）。所以选型维度稳定为"任务重量 / 计费 / 运行时"三项，调用入口降为集成约束。
