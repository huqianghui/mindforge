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
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/ai-services/speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)
  - 推断｜2026-07-19｜支持｜[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **复核**：2026-11-07 确认——依据：依据：Voice Live how-to https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to ——“The endpoint is the same for all models. The only difference is the required model query parameter”，与原文“统一在同一协议、切换只改 model 配置”一致；interim response 文档注明…

> Voice Live API 同时支持原生 Realtime（端到端多模态）与级联（任意 LLM + Azure Speech STT/TTS）两条路线，且统一在同一 WebSocket 协议后——切换只是改 `model` 配置，不是重构架构。这弱化了本决策"选定一条架构路线"的前提：在 Voice Live 之上，级联 vs 端到端从一次性架构决策降级为可逐会话调整的配置项，"分层用模型"（简单问答用 Realtime、复杂推理走级联+Agent）成为新的可行解。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9dd65b5d
