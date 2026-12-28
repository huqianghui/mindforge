---
title: "framework 正在变成协议后面可互换的 backend——前端经 AG-UI、调用方经 Responses / Invocations / A2A、训练侧经 rollout 接口，都不关心 agent 用哪个框架写"
id: agent-framework-c06
tags:
  - wiki
  - claim
---

### Claim: framework 正在变成协议后面可互换的 backend——前端经 AG-UI、调用方经 Responses / Invocations / A2A、训练侧经 rollout 接口，都不关心 agent 用哪个框架写
- **ID**：agent-framework-c06
- **关于**：[[agent-framework]]、[[agent-infra-three-layers]]、[[a2a-protocol]]、[[ag-ui-protocol]]
- **关于关系**：[[agent-framework]] `part-of` [[agent-infra-three-layers]]；[[agent-framework]] `uses` [[ag-ui-protocol]]；[[a2a-protocol]] `contrasts` [[agent-framework]]
- **来源**：[[AG-UI协议解析]]、[[Foundry-Agent三种形态对比与选型]]、[[Agent-Lightning系列08：RL实战]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AG-UI协议解析]]
  - 推断｜2026-11-16｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 推断｜2026-11-16｜支持｜[[Agent-Lightning系列08：RL实战]]
  - 官方文档｜2026-12-28｜支持｜[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)｜容器可暴露 Responses、Invocations、Invocations(WebSocket)、Activity，另有 A2A passthrough（预览）；框架无关的协议库
  - 官方文档｜2026-12-28｜支持｜[ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui)｜AG-UI 内置于 Microsoft Agent Framework、Google ADK、Mastra 等，LangChain、CrewAI 为合作方
  - 官方文档｜2026-12-28｜限定｜[microsoft/agent-lightning](https://github.com/microsoft/agent-lightning)｜v1.0 examples 目录不再含 spider、chartqa、unsloth，框架无关例证现仅 calc_x（AutoGen）等
- **复核**：2026-12-28 修订——依据：[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)、[ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui)、[microsoft/agent-lightning](https://github.com/microsoft/agent-lightning)

> AG-UI 的官方集成按 Agent Framework（LangGraph、CrewAI、Microsoft Agent Framework、Google ADK、Mastra）分类，前端不改代码就能换 backend；Hosted Agent 对外暴露 /responses、/invocations、/invocations_ws，另有 Activity（接 Teams / M365）与 A2A passthrough（预览），容器里用什么框架平台不管；Agent Lightning 早期版本的例子里同一套 VERL trainer 训练 AutoGen（calc_x）、LangGraph（spider、chartqa）和 OpenAI Agents SDK（unsloth SFT）写的 agent，trainer 零修改（v1.0 的 examples 目录已重组，spider、chartqa、unsloth 不在其中，calc_x 仍在）（见 [[environment-agnostic]]）。推论：选框架看的是写起来顺不顺、状态模型合不合适，迁移成本被压在协议与外置状态上——这正是三层之间 Framework ↔ Runtime 的那组接口（[[agent-infra-three-layers]]）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a93cc5f4
- 2026-12-25 14:17｜/edge-claims｜关于关系 agent-framework `part-of` agent-infra-t…→agent-framework `part-of` agent-infra-t…｜不变｜边 Claim 归位：补说明 [[a2a-protocol]] `contrasts` [[agent-framework]]（framework 变成协议后面可互换的 backend，与 A2A 的分界，2026-12-25 用户确认）｜校验 fa83e75b
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Hosted agents in Fou…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：AG-UI 集成清单与 Hosted Agent 协议核到，判断成立；但 Hosted Agent 对外协议已不止三个（新增 Activity 与 A2A passthrough 预览），AG-UI 集成清单也变了；Agent Lightning 例子里 spider、chartqa、unsloth 在 v1.0 的 examples 目录已不存在，只剩 calc_x（AutoGen）等。｜校验 9f448a25
