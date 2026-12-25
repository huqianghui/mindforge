---
title: "Foundry 的产品差异在\"运行时归谁\"——Prompt Agent 是 Foundry 帮你运行，Hosted Agent 是你运行、Foundry 托管；Workflow Agent 已移出官方类型（定于 2026-12-01 退役）"
id: foundry-agent-service-c01
tags:
  - wiki
  - claim
---

### Claim: Foundry 的产品差异在"运行时归谁"——Prompt Agent 是 Foundry 帮你运行，Hosted Agent 是你运行、Foundry 托管；Workflow Agent 已移出官方类型（定于 2026-12-01 退役）
- **ID**：foundry-agent-service-c01
- **关于**：[[foundry-agent-service]]、[[foundry-agent-type-selection]]
- **关于关系**：[[foundry-agent-service]] `constrains` [[foundry-agent-type-selection]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]、[[Foundry-Agent与Copilot-Studio的选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **最近核实**：2026-07-19
- **等级**：可用
- **置信度**：0.75
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 官方文档｜2026-07-19｜支持｜[Agent Service Overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)｜官方类型 Prompt / Hosted 的定义

> Prompt Agent：planner 黑盒、状态由 Thread / Run 承载、调用面是 Responses API，只能用 Foundry 支持的模型；内容安全（Prompt Shield、Content Filter）、审计、成本追踪开箱即用，是 Voice Live agent 绑定唯一支持的类型。Hosted Agent：LangGraph、Agent Framework、OpenAI Agents SDK 等任意框架，镜像推 ACR，Foundry 分配算力、签发专属 Entra agent identity 和 endpoint；planner、记忆、模型（含第三方模型，风险自负）都归你；内容层防护不默认带，要显式配置 `rai_config` 平台 guardrail（2026-11-24 按官方 guardrail 文档修订，原写"自己补"），planner 内部可观测性要自己补。类比：Prompt 之于 Hosted，如 Azure Functions 之于 Kubernetes。Prompt 与 Hosted 是单个 agent 的两种运行时归属，原来的 Workflow 是之上的编排层，现由 Agent Framework 代码、harness 原语和 A2A 承接。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f78a4682
- 2026-12-25 14:23｜/edge-claims｜关于 foundry-agent-service→foundry-agent-service、foundry-agent-typ…；关于关系 （无）→foundry-agent-service `constrains` foun…｜不变｜边 Claim 归位：产品差异在运行时归谁，决定选型（2026-12-25 第三轮，用户确认准则）｜校验 8aba9362
