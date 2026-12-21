---
title: "Semantic VAD 本质是 Turn-Taking Policy 的接口壳而非独立 VAD 模块"
id: speech-technology-stack-c06
tags:
  - wiki
  - claim
---

### Claim: Semantic VAD 本质是 Turn-Taking Policy 的接口壳而非独立 VAD 模块
- **ID**：speech-technology-stack-c06
- **关于**：[[speech-technology-stack]]、[[turn-taking]]、[[voice-activity-detection]]
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：OpenAI 文档 https://developers.openai.com/api/reference/resources/realtime/client-events 称 eagerness 对应最长超时 8s/4s/2s；https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to 显示 Azure 另有 azure_semantic_vad 与多语种版本，独立于 GPT-4o

> **现行结论（2026-11-07 降级）**：“policy threshold / reward tradeoff”无官方依据，且 Azure semantic VAD 不是 GPT-4o 内部能力
>
> 以下为原记录：
> eagerness 参数实际调整的是模型内部 policy threshold / reward tradeoff，而非传统 VAD 参数。Semantic VAD 不可用第三方 VAD 替换，它是 GPT-4o 内部 turn-taking 能力的对外暴露接口。
