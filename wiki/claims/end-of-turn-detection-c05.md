---
title: "Azure EoU 有两种实现、可达性不同——文本型（`semantic_detection_v1_multilingual`）工作在识别文本上、需要 Voice Live 自己的识别器、只在级联可用；音频型（`smart_end_of_turn_detection`）工作在输入音频流上、所有管线可用，是严格超集；分段行为实测等价，`timeout_ms` 调到 1000 判定延迟即持平"
id: end-of-turn-detection-c05
tags:
  - wiki
  - claim
---

### Claim: Azure EoU 有两种实现、可达性不同——文本型（`semantic_detection_v1_multilingual`）工作在识别文本上、需要 Voice Live 自己的识别器、只在级联可用；音频型（`smart_end_of_turn_detection`）工作在输入音频流上、所有管线可用，是严格超集；分段行为实测等价，`timeout_ms` 调到 1000 判定延迟即持平
- **ID**：end-of-turn-detection-c05
- **关于**：[[end-of-turn-detection]]
- **来源**：[[Voice-Live系列15：realtime模型与数字人]]（第三节）
- **首次出现**：2026-10-05
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-05｜支持｜[[Voice-Live系列15：realtime模型与数字人]]｜n=5（五组合可达性矩阵 + 分段对照，每种配置 1 次）
  - 官方文档｜2026-12-28｜支持｜[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)｜音频型 smart_end_of_turn_detection 直接作用于输入音频流，与文本型 RealtimeEOUDetection 并列
  - 官方文档｜2026-12-28｜限定｜[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)｜音频型在 2026-06-01-preview 才新增，2026-04-10 版 Reference 无此项
- **复核**：2026-12-28 修订——依据：[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)

> realtime 在生产会话形状下被拒，报文明说 "Text-based end-of-utterance detection requires a local speech recognizer and is only supported on cascaded pipelines"——SDK 里 EoU 是两个类，此前用的是只有级联才有的文本型。同一会话只换 EoU：原生 `gpt-realtime-2.1` / `1.5` 与 BYOM realtime profile 文本型拒、音频型收；原生 chat 模型与 BYOM chat profile 两种都收。分段对照（20 ms 帧实时喂、模型固定 chat）：文本型声称的"更干净、更少碎片"优势没有出现，带 1.2 s 停顿的输入两边都切两段、转写逐字相同；音频型默认晚约 0.3～0.5 s，`timeout_ms` 1000 即持平（−0.16～+0.20 s），**700 反而合并成一段并推迟到 9 s、行为变质——不是越小越快**。坑：中文素材用 macOS `say` 合成两边都不干净，换成产品实际用的 Azure TTS 合成后持平，素材问题会伪装成被测对象的差异。决策：统一到音频型 @1000 ms、删掉文本型分支与为它存在的管线开关。本页首条 Claim"音频原生是新增不是替换"在 Azure 上获得具体形态：两种实现并存，但可达性让音频型成为默认。方法学：从一次失败推"realtime 不可能"是本轮连错三次的同一毛病，正确做法是把 SDK 同类型列全各测一次。


> 2026-12-28 复核补充：音频型 `smart_end_of_turn_detection` 自 2026-06-01-preview 起出现在 Voice Live API Reference，2026-04-10 版里没有；文本型与音频型的划分官方有定义，可达性与分段等价性仍只来自上面的实测。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7（五组合可达性矩阵 + 分段对照，每种配置仅 1 次、真人录音未覆盖）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4413437e
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-10-08→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 修订——依据：[Voice Live API Refer…；新增证据 官方文档/支持、官方文档/限定；引文改写｜状态 stale→active｜修订：官方 Reference 确实把 EOU 分成两种——`RealtimeEOUDetection`（semantic_detection_v1 / _multilingual）与 `SmartEndOfTurnDetection`（"Operates directly on the input audio stream rather than text"），"文本型 vs 音频型"的划分被官方印证；但官方文档没写"文本型只在级联可用"的报错，也没写"所有管线可用、严格超集"，这些只来自本人实测；另外音频型只出现在 2026-06-01-preview（标为 New），2026-04-10 版 Reference 里没有，正文应注明"预览"。｜校验 74501a45
