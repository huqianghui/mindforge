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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 官方文档｜2026-07-19｜支持｜[Agent Service Overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)｜官方类型 Prompt / Hosted 的定义
  - 官方文档｜2026-12-28｜支持｜[What is Foundry Agent Service?](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)｜三类 agent：prompt、voice-based prompt、hosted；Hosted 为容器，托管 endpoint、扩缩与身份；Copilot harness 下仍是 prompt agent
  - 官方文档｜2026-12-28｜支持｜[Add guardrails to a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/add-hosted-agent-guardrails)｜Hosted 内容安全通过 rai_config 显式配置，省略则无该层 guardrail
  - 官方文档｜2026-12-28｜限定｜[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)｜Voice Live 已可直连 Responses 与 Invocations 协议的 Hosted Agent，Voice Live 绑定不再只认 Prompt Agent
- **复核**：2026-12-28 修订——依据：[What is Foundry Agent Service?](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)、[Add guardrails to a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/add-hosted-agent-guardrails)、[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)

> Prompt Agent：planner 黑盒、对话状态由平台承载、调用面是 Responses API（可选 Microsoft Copilot harness 预览，仍是 prompt agent），只能用 Foundry 支持的模型；内容安全（Prompt Shield、Content Filter）、审计、成本追踪开箱即用，可经 Voice Live 绑定做语音 agent（Hosted Agent 现在也能接 Voice Live，见 foundry-agent-service-c04）。Hosted Agent：LangGraph、Agent Framework、OpenAI Agents SDK 等任意框架，镜像推 ACR，Foundry 分配算力、签发专属 Entra agent identity 和 endpoint；planner、记忆、模型（含第三方模型，风险自负）都归你；内容层防护不默认带，要显式配置 `rai_config` 平台 guardrail（2026-11-24 按官方 guardrail 文档修订，原写"自己补"），planner 内部可观测性要自己补。类比：Prompt 之于 Hosted，如 Azure Functions 之于 Kubernetes。Prompt 与 Hosted 是单个 agent 的两种运行时归属，原来的 Workflow 是之上的编排层，现由 Agent Framework 代码、harness 原语和 A2A 承接。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f78a4682
- 2026-12-25 14:23｜/edge-claims｜关于 foundry-agent-service→foundry-agent-service、foundry-agent-typ…；关于关系 （无）→foundry-agent-service `constrains` foun…｜不变｜边 Claim 归位：产品差异在运行时归谁，决定选型（2026-12-25 第三轮，用户确认准则）｜校验 8aba9362
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-11-07→2026-12-28；复核 （无）→2026-12-28 修订——依据：[What is Foundry Agen…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜状态 stale→active｜修订：核心划分（Prompt 由 Foundry 运行、Hosted 自带代码与框架、专属 Entra 身份与 endpoint、Workflow 退役）全部核到；变化在细节：官方现列三类（prompt、voice-based prompt、hosted）；Voice Live 已能直连 Hosted Agent，"唯一支持"不再成立；Prompt Agent 另可选 Microsoft Copilot harness（仍是 prompt agent）；"Thread / Run"是旧说法，新版以 Responses API 与 conversation 为主，本轮未核到 Thread / Run 的现行文档。｜校验 655e5e89
