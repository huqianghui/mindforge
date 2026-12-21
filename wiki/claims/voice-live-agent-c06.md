---
title: "Azure Voice Live 是托管语音层——可挂 Realtime S2S、级联、混合式、BYOM 或 Agent"
id: voice-live-agent-c06
tags:
  - wiki
  - claim
---

### Claim: Azure Voice Live 是托管语音层——可挂 Realtime S2S、级联、混合式、BYOM 或 Agent
- **ID**：voice-live-agent-c06
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：依据：https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to 与 data-privacy 页：Voice Live 同时支持原生模型、BYOM、Foundry Agent；Azure/VoiceLive/Voice-Live系列14：模型接入的三条路径.md三条接入路径；Azure/VoiceLive/Voice-Live系列04：GPT-Live-1对数字人方案的影响.md 混合式

> **现行结论（2026-11-07 修订）**：“走全托管端到端路线”过窄，改为“托管语音层，可挂 Realtime（S2S）、级联、混合式、BYOM 或 Agent”
>
> 以下为原记录：
> STT、GPT Realtime、TTS、VAD、降噪、回声消除全部云端处理，原生 Avatar 集成。牺牲自托管控制换取更低集成复杂度。
