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
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AG-UI协议解析]]
  - 推断｜2026-11-16｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 推断｜2026-11-16｜支持｜[[Agent-Lightning系列08：RL实战]]

> AG-UI 的官方集成按 Agent Framework（LangGraph、CrewAI、Microsoft Agent Framework、Google ADK、Mastra）分类，前端不改代码就能换 backend；Hosted Agent 对外只暴露 /responses、/invocations、/invocations_ws，容器里用什么框架平台不管；Agent Lightning 的例子里同一套 VERL trainer 训练 AutoGen（calc_x）、LangGraph（spider、chartqa）和 OpenAI Agents SDK（unsloth SFT）写的 agent，trainer 零修改（见 [[environment-agnostic]]）。推论：选框架看的是写起来顺不顺、状态模型合不合适，迁移成本被压在协议与外置状态上——这正是三层之间 Framework ↔ Runtime 的那组接口（[[agent-infra-three-layers]]）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a93cc5f4
- 2026-12-25 14:17｜/edge-claims｜关于关系 agent-framework `part-of` agent-infra-t…→agent-framework `part-of` agent-infra-t…｜不变｜边 Claim 归位：补说明 [[a2a-protocol]] `contrasts` [[agent-framework]]（framework 变成协议后面可互换的 backend，与 A2A 的分界，2026-12-25 用户确认）｜校验 fa83e75b
