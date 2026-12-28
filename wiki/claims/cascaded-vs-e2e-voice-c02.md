---
title: "Voice Live 把级联与端到端统一在同一 API 后面，切换成本降到配置级"
id: cascaded-vs-e2e-voice-c02
tags:
  - wiki
  - claim
---

### Claim: Voice Live 把级联与端到端统一在同一 API 后面，切换成本降到配置级
- **ID**：cascaded-vs-e2e-voice-c02
- **关于**：[[cascaded-vs-e2e-voice]]
- **来源**：[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-07-19
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/ai-services/speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)
  - 推断｜2026-07-19｜支持｜[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
  - 官方文档｜2026-12-28｜限定｜[Use GPT-Live in Voice Live](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-gpt-live)｜失效：链接地址写错（应为 how-to-voice-live-gpt-live），改记为下一条；原说明：托管 GPT-Live（预览）走独立的 live 路由与 session.start 事件，只支持内置 GPT-Live 音色
  - 官方文档｜2026-12-28｜限定｜[Use GPT-Live with the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-gpt-live)｜原句：Send session.start as the first event；The model is selected in session.start, not in the URL；audio.output.voice 只支持内置 GPT-Live 音色，Custom voices aren't supported
- **复核**：2026-12-28 修订——依据：cascaded-vs-e2e-voice-c04 的 12-28 复核依据

> Voice Live API 同时支持原生 Realtime（端到端多模态）与级联（任意 LLM + Azure Speech STT/TTS）两条路线，且统一在同一 WebSocket 协议后——切换只是改 `model` 配置，不是重构架构。这弱化了本决策"选定一条架构路线"的前提：在 Voice Live 之上，级联 vs 端到端从一次性架构决策降级为可逐会话调整的配置项，"分层用模型"（简单问答用 Realtime、复杂推理走级联+Agent）成为新的可行解。


> 2026-12-28 范围限定：同一入口、改 model 就能切换，对 realtime 与级联类模型成立；托管 GPT-Live 走独立的 live 入口（/voice-live/live/sessions、session.start），切过去是换路由，不只是改配置。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9dd65b5d
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜最近更新 2026-11-07→2026-12-28；复核 2026-11-07 确认——依据：依据：Voice Live how-to …→2026-12-28 修订——依据：cascaded-vs-e2e-voice…；新增证据 官方文档/限定；引文改写｜不变｜修订：冲突 #5：配置级切换对 realtime 与级联类模型成立，托管 GPT-Live 走独立 live 入口｜校验 6f202043
- 2026-12-28 19:02｜人工（/detect-conflict 裁决）｜新增证据 官方文档/限定；证据说明改动 官方文档 2026-12-28（标失效）｜不变｜修正：证据链接写错，标失效并补正确地址｜校验 498815db
