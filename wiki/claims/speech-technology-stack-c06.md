---
title: "Semantic VAD 是 Azure 的独立能力，不是 GPT-4o 的内部能力；\"Turn-Taking Policy 接口壳\"的说法没有官方依据"
id: speech-technology-stack-c06
tags:
  - wiki
  - claim
---

### Claim: Semantic VAD 是 Azure 的独立能力，不是 GPT-4o 的内部能力；"Turn-Taking Policy 接口壳"的说法没有官方依据
- **ID**：speech-technology-stack-c06
- **关于**：[[speech-technology-stack]]、[[turn-taking]]、[[voice-activity-detection]]
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[developers.openai.com/api/reference/resources/real](https://developers.openai.com/api/reference/resources/realtime/client-events)
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/ai-services/speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)
  - 推断｜2026-04-30｜支持｜[[Speech技术全景]]
- **复核**：2026-11-07 降级——依据：依据：OpenAI 文档 https://developers.openai.com/api/reference/resources/realtime/client-events 称 eagerness 对应最长超时 8s/4s/2s；https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to 显示 Azure 另有 azure_semantic_vad 与多语种版本，独立于 GPT-4o

> **原论断**：Semantic VAD 本质是 Turn-Taking Policy 的接口壳而非独立 VAD 模块
>
> **修订说明（2026-11-07 降级）**：“policy threshold / reward tradeoff”无官方依据，且 Azure semantic VAD 不是 GPT-4o 内部能力
>
> 以下为原记录：
> eagerness 参数实际调整的是模型内部 policy threshold / reward tradeoff，而非传统 VAD 参数。Semantic VAD 不可用第三方 VAD 替换，它是 GPT-4o 内部 turn-taking 能力的对外暴露接口。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c59497a8
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Semantic VAD 本质是 Turn-Taking Policy 的接口…→Semantic VAD 是 Azure 的独立能力，不是 GPT-4o 的内…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 6e444b40
