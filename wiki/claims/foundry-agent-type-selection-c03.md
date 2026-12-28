---
title: "Voice Live 与两类 Agent 的接法不同——Prompt Agent 按 agent 绑定（语音在外），Hosted Agent 可经 Responses / Invocations 协议直连，也可用 invocations_ws 把语音放进容器"
id: foundry-agent-type-selection-c03
tags:
  - wiki
  - claim
---

### Claim: Voice Live 与两类 Agent 的接法不同——Prompt Agent 按 agent 绑定（语音在外），Hosted Agent 可经 Responses / Invocations 协议直连，也可用 invocations_ws 把语音放进容器
- **ID**：foundry-agent-type-selection-c03
- **关于**：[[foundry-agent-type-selection]]、[[voice-live-agent]]
- **关于关系**：[[voice-live-agent]] `grounds` [[foundry-agent-type-selection]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Quickstart: Voice Live with Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-agents-quickstart)
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 官方文档｜2026-12-28｜支持｜[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)｜原句：Hosted agents support two protocols — Responses and Invocations. Voice Live works with both
- **复核**：2026-12-28 修订——依据：[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)

> **原论断**：Voice Live 与两类 Agent 的组合方向相反
>
> **修订说明（2026-12-28 修订）**：原标题"组合方向相反"、正文"agent_id 直连 Hosted 属未定义行为"。官方现已写明 Voice Live 可直连 Hosted Agent 的两种协议，"语音在外 / 在内"不再是两类 agent 的唯一区别，改为"接法不同"；与 foundry-agent-service-c04 口径一致（/detect-conflict 冲突 #1）。
>
> 以下为原记录：
>
> Prompt Agent 组合语音：Voice Live 在外持有语音层，通过 `agent_id` 把 Agent 挂进来（语音在外，Agent 在内）。Hosted Agent 组合语音：走 `/invocations_ws` 协议，语音处理进容器（语音在内）。用 Voice Live `agent_id` 直连 Hosted Agent 属未定义行为，官方未支持。

> **2026-11-07 修订**：Prompt Agent 经 `agent_id` + 项目参数接 Voice Live 的路径仍在，可指定 agent 版本、可跨 Foundry 资源连接；官方现在建议新语音场景优先用 Foundry voice agents（preview，Prompt Agent 打开语音模式，自带电话与语音链路 tracing）。Hosted 一侧仍走 `invocations_ws`，`agent_id` 直连 Hosted 仍无文档。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9a0e8fc9
- 2026-12-25 14:49｜/edge-claims｜关于 foundry-agent-type-selection→foundry-agent-type-selection、voice-live…；关于关系 （无）→voice-live-agent `grounds` foundry-agen…｜不变｜边 Claim 归位：Voice Live 与两类 Agent 的组合方向相反，是选型依据（2026-12-25 第三轮，用户确认准则）｜校验 7abd8f5f
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜论断 Voice Live 与两类 Agent 的组合方向相反→Voice Live 与两类 Agent 的接法不同——Prompt Agen…；最近更新 2026-11-07→2026-12-28；复核 2026-11-07 修订——依据：[Quickstart: Voice Li…→2026-12-28 修订——依据：[Use Voice Live with …；新增证据 官方文档/支持；引文改写｜不变｜修订：冲突 #1：Voice Live 现可直连 Hosted Agent 的 Responses 与 Invocations 协议，"方向相反、直连无文档"不再成立｜校验 698e0c45
