---
title: "给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 region 预部署的清单、BYOM 用 `profile` 选上游协议并随之定死直通或级联、Agent 三件套无 profile、架构由 agent 侧所选模型决定；\"not supported in this region\" 与 \"Bring Your Own Model\" 是两扇门而非矛盾"
id: voice-live-agent-c23
tags:
  - wiki
  - claim
---

### Claim: 给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 region 预部署的清单、BYOM 用 `profile` 选上游协议并随之定死直通或级联、Agent 三件套无 profile、架构由 agent 侧所选模型决定；"not supported in this region" 与 "Bring Your Own Model" 是两扇门而非矛盾
- **ID**：voice-live-agent-c23
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列14：模型接入的三条路径]]
- **首次出现**：2026-10-05
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-05｜支持｜[[Voice-Live系列14：模型接入的三条路径]]｜步骤：同一资源上原生 model 与 BYOM 分别建连探测
  - 官方文档｜2026-12-28｜支持｜[Bring Your Own Model with Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-bring-your-own-model)｜四种模式：byom-azure-openai-realtime、byom-foundry-openai-responses（For an Azure OpenAI model that supports Responses ... use the recommended Responses profile）、byom-azure-openai-chat-completion、byom-foundry-anthropic-messages；并提示新应用优先用搭配自部署模型的 Foundry voice agent
  - 官方文档｜2026-12-28｜支持｜[Use GPT-Live with the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-gpt-live)｜GPT-Live 自己的 BYOM：profile=byom-azure-openai-live，走 /voice-live/live/sessions
  - 官方文档｜2026-12-28｜限定｜[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)｜原句：The service derives the architecture, real-time or cascaded, from the model you select（kind: voice 的语音 agent）
- **复核**：2026-12-28 修订——依据：[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)

> **原论断**：给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 region 预部署的清单、BYOM 用 `profile` 选上游协议并随之定死直通或级联、Agent 三件套无 profile 且架构上是级联；"not supported in this region" 与 "Bring Your Own Model" 是两扇门而非矛盾
>
> **修订说明（2026-12-28 修订）**：原标题写"Agent 三件套无 profile 且架构上是级联"。官方 Configure a voice agent 写明语音 agent 的架构按所选模型取 realtime 或级联；普通 Prompt Agent 经三件套连接时是否有 realtime 未实测。改为"由 agent 侧所选模型决定"（/detect-conflict 冲突 #9）。
>
> 以下为原记录：
>
> 三条路径是三组互斥的连接参数：① 原生 `model=<name>`，Azure 预部署全托管，清单是全局"支持"清单、开通按 region，文档领先 rollout（两次探测相隔 12 天就有模型从拒到收），能不能用要对目标资源实测；② BYOM `model=<你的 deployment>` + `profile`，模型在自己的 Foundry 资源里（普通 Speech 资源不支持，跨资源加 `foundry-resource-override`，chat / anthropic 模式需 managed identity 有 deployment 权限），**不查** region 清单；③ Agent 三件套（`agent_name` / `agent_version` / `project_name`），大脑与编排配在 Foundry 侧。**profile 不是配置档案而是集成模式**：它只作用在"想"这一步，选 Voice Live 用哪套上游协议调你的 deployment——`byom-azure-openai-realtime` 音频直通，`byom-foundry-openai-responses`（支持 Responses 的文本模型，官方推荐）、`byom-azure-openai-chat-completion` 与 `byom-foundry-anthropic-messages` 级联；GPT-Live 另走 `/voice-live/live/sessions`，用 `byom-azure-openai-live` 直通（2026-12-28 复核补齐）（Voice Live 保留 STT / TTS / avatar，只把"想"以文本交出去）；协议定了音频路径就定了，"原生 Realtime vs 级联"的取舍在 BYOM 里变成一个 profile 开关。不能从部署名推断（名字是任意字符串、直通还是级联是主动架构选择、跨厂商协议是硬差异），现在已经有了 Responses profile，但它统一不掉另外几条（realtime 被**传输物理**隔开——要双向流式音频 WebSocket 而非 request/response；anthropic 被**厂商边界**隔开），所以 profile 短期不会消失。决定性证据：原生路径被拒的三个模型恰是文档点名"支持但未预部署、请走 BYOM"的三个；同名同资源原生拒、BYOM 通；BYOM 建连不校验部署名，但校验 profile 与协议匹配。方法学：`invalid_model` 区分不了"region 没开"与"名字不存在"，结论只写到证据能支持的那一步。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8（同资源原生 / BYOM 建连探测 + 官方 BYOM 专页与博客原话对照）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8fdbf4bd
- 2026-12-28 13:45｜/revalidate｜最近更新 2026-10-08→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Bring Your Own Model…；新增证据 官方文档/支持、官方文档/支持；引文改写｜状态 stale→active｜修订：BYOM 现为四种 profile（新增 byom-foundry-openai-responses，官方推荐给支持 Responses 的模型），GPT-Live 另有 byom-azure-openai-live；三条路径的判断不变｜校验 5dc09338
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜论断 给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 regio…→给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 regio…；复核 2026-12-28 修订——依据：[Bring Your Own Model…→2026-12-28 修订——依据：[Configure a voice ag…；新增证据 官方文档/限定；引文改写｜不变｜修订：冲突 #9：Agent 路径的架构由 agent 侧所选模型决定，kind voice 语音 agent 官方写明可为 realtime 或级联｜校验 a697192b
