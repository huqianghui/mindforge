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
- **关于关系**：[[agent-framework]] `part-of` [[agent-infra-three-layers]]；[[agent-framework]] `uses` [[ag-ui-protocol]]
- **来源**：[[AG-UI协议解析]]、[[Foundry-Agent三种形态对比与选型]]、[[Agent-Lightning系列08：RL实战]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-16
- **置信度**：0.65
- **状态**：active

> AG-UI 的官方集成按 Agent Framework（LangGraph、CrewAI、Microsoft Agent Framework、Google ADK、Mastra）分类，前端不改代码就能换 backend；Hosted Agent 对外只暴露 /responses、/invocations、/invocations_ws，容器里用什么框架平台不管；Agent Lightning 的例子里同一套 VERL trainer 训练 AutoGen（calc_x）、LangGraph（spider、chartqa）和 OpenAI Agents SDK（unsloth SFT）写的 agent，trainer 零修改（见 [[environment-agnostic]]）。推论：选框架看的是写起来顺不顺、状态模型合不合适，迁移成本被压在协议与外置状态上——这正是三层之间 Framework ↔ Runtime 的那组接口（[[agent-infra-three-layers]]）。
