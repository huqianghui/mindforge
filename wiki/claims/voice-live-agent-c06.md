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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/ai-services/speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)
  - 推断｜2026-04-13｜支持｜[[Voice-Live系列01：Agent实现架构]]
- **复核**：2026-11-07 修订——依据：依据：https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to 与 data-privacy 页：Voice Live 同时支持原生模型、BYOM、Foundry Agent；Azure/VoiceLive/Voice-Live系列14：模型接入的三条路径.md三条接入路径；Azure/VoiceLive/Voice-Live系列04：GPT-Live-1对数字人方案的影响.md 混合式

> **修订说明（2026-11-07 修订）**：“走全托管端到端路线”过窄，改为“托管语音层，可挂 Realtime（S2S）、级联、混合式、BYOM 或 Agent”
>
> 以下为原记录：
> STT、GPT Realtime、TTS、VAD、降噪、回声消除全部云端处理，原生 Avatar 集成。牺牲自托管控制换取更低集成复杂度。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 02204a73
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 17335721
