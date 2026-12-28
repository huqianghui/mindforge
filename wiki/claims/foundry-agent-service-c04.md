---
title: "Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 对 Prompt 与 Hosted 两类 agent 接法不同，Copilot Studio 调 Foundry agent 要经 connected agent 且须开 Activity 协议，治理在 Entra Agent ID 与 Agent 365 汇合"
id: foundry-agent-service-c04
tags:
  - wiki
  - claim
---

### Claim: Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 对 Prompt 与 Hosted 两类 agent 接法不同，Copilot Studio 调 Foundry agent 要经 connected agent 且须开 Activity 协议，治理在 Entra Agent ID 与 Agent 365 汇合
- **ID**：foundry-agent-service-c04
- **关于**：[[foundry-agent-service]]、[[copilot-studio]]、[[foundry-agent-type-selection]]
- **关于关系**：[[copilot-studio]] `contrasts` [[foundry-agent-service]]；[[copilot-studio]] `contrasts` [[foundry-agent-type-selection]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[Foundry-Agent三种形态对比与选型]]、[[Entra-Agent-ID的双层身份模型]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 推断｜2026-10-27｜支持｜[[Entra-Agent-ID的双层身份模型]]
  - 官方文档｜2026-12-28｜反对｜[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)｜失效：反对的是修订前的旧标题，标题已改为新结论，改记为下一条支持；原说明：Voice Live 可直连 Responses 与 Invocations 协议的 Hosted Agent，不再只认 Prompt Agent
  - 官方文档｜2026-12-28｜支持｜[Add a Foundry agent as a connected agent (Microsoft Copilot)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-agent-foundry)｜Copilot Studio 里 Microsoft Copilot harness 主 agent 可把 Foundry agent 加为 connected agent，前提是 Foundry agent 开启 Activity 协议
  - 官方文档｜2026-12-28｜支持｜[Publish agents to Microsoft Copilot and Microsoft Teams](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot)｜Foundry agent 可发布到 Copilot 与 Teams 的 agent 商店
  - 官方文档｜2026-12-28｜支持｜[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)｜支持修订后的新标题：Voice Live 可直连 Responses 与 Invocations 协议的 Hosted Agent，不再只认 Prompt Agent
- **复核**：2026-12-28 修订——依据：[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)、[Add a Foundry agent as a connected agent (Microsoft Copilot)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-agent-foundry)、[Publish agents to Microsoft Copilot and Microsoft Teams](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot)

> **原论断**：Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 的 agent 绑定只认 Prompt Agent，Copilot Studio 调 Foundry agent 要经 connected agent，治理在 Entra Agent ID 与 Agent 365 汇合
>
> **修订说明（2026-12-28 修订）**：原来说 Voice Live agent 绑定只认 Prompt Agent、Hosted 只能走 invocations_ws；现在官方文档写明 Voice Live 可直连 Hosted 的 Responses 与 Invocations 协议，故改成"接法不同"而非"只认 Prompt"。
>
> 以下为原记录：
>
> Voice Live 与两类 agent 的接法不同：Prompt Agent 在 Voice Live 里按 agent 绑定（Voice Live 在外）；Hosted Agent 现有三条路——Responses 协议经 AgentSessionConfig 直连、Invocations 协议按 Voice Live 兼容声明直连、或用 invocations_ws 在容器内自带语音管线（另有 conversationEngine 的 hosted_agent 桥接方式）。Copilot Studio 一侧，以 Microsoft Copilot harness 为主 agent 的 Copilot Studio 智能体可以把 Foundry agent 挂成 connected agent（Foundry agent 须先开启 Activity 协议）；Foundry agent 能发布进 M365 Copilot 的 Agent Store。两边的 agent 都有 Entra Agent ID，由 Agent 365 统一登记和做访问控制。选型越来越像"每一层用谁"的分层组合：员工在 M365 / Teams 里用先看 Copilot Studio，自有产品后端与外部客户用 Foundry，大脑要自己控制（自定义 planner、长期记忆、非微软模型）就上 Hosted Agent。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0ee338cd
- 2026-12-25 14:23｜/edge-claims｜关于 foundry-agent-service、copilot-studio→foundry-agent-service、copilot-studio、fo…；关于关系 foundry-agent-service `contrasts` copil…→foundry-agent-service `contrasts` copil…｜不变｜边 Claim 归位：两个支柱的硬约束集中在接缝上（2026-12-25 第三轮，用户确认准则）｜校验 9a4d1767
- 2026-12-28 16:26｜/revalidate｜论断 Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 的…→Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 对…；最近更新 2026-11-07→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Use Voice Live with …；新增证据 官方文档/反对、官方文档/支持、官方文档/支持；引文改写｜状态 stale→conflicting｜修订：Voice Live 一半已被官方推翻（Voice Live 现可直连 Hosted Agent 的 Responses 与 Invocations 协议，另有 conversation engine 与 invocations_ws 桥接），"agent_id 直连 Hosted 无文档支持"与"只认 Prompt Agent"不再成立；Copilot Studio 的 connected agent 与 Foundry 发布到 M365 的部分仍成立，且多了前置条件（Foundry agent 须开 Activity 协议）。｜校验 0a84080c
- 2026-12-28 16:29｜/revalidate｜新增证据 官方文档/支持；证据说明改动 官方文档 2026-12-28（标失效）｜等级 待验证→可用；置信度 0.5→0.75；状态 conflicting→active｜修正：反对证据针对的是修订前的旧标题，标失效并改记为支持新标题｜校验 9c3f9e7b
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 foundry-agent-service `contrasts` copil…→copilot-studio `contrasts` foundry-agen…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 ae6b9a01
