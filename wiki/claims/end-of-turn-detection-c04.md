---
title: "配置与验证细节——嵌在 turn_detection 内、字段名随版本变过、生效核验看 session.updated 回显与误判完成率"
id: end-of-turn-detection-c04
tags:
  - wiki
  - claim
---

### Claim: 配置与验证细节——嵌在 turn_detection 内、字段名随版本变过、生效核验看 session.updated 回显与误判完成率
- **ID**：end-of-turn-detection-c04
- **关于**：[[end-of-turn-detection]]
- **来源**：[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列08：应答门控]]
  - 官方文档｜2026-09-24｜支持｜[Voice Live API reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)｜turn_detection 内的 EOU 字段
  - 官方文档｜2026-12-28｜支持｜[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)｜RealtimeEOUDetection：threshold_level 四档、timeout_ms 默认 1000、model 两种及语言范围
  - 官方文档｜2026-12-28｜限定｜[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)｜新增 model=smart_end_of_turn_detection（音频型），EOU 不再只有两个文本型 model
  - 官方文档｜2026-12-28｜限定｜[Voice Live API Reference 2025-10-01](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2025-10-01)｜2025-10-01 版已是 threshold_level / timeout_ms，字段改名早于 2026-04-10
- **复核**：2026-12-28 修订——依据：[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)、[Voice Live API Reference 2025-10-01](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2025-10-01)

> EOU 不是独立 session 字段，三种 VAD 类型都能挂。`threshold_level`：low/medium/high/default（default=medium；官方原话 "With a lower setting the probability the sentence is complete will be higher"——low 手快、high 保守）；文本型 `model` 二选一：`semantic_detection_v1` 仅英语、multilingual 十种语言，其他语言被忽略等于没配；2026-06-01-preview 另增音频型 `smart_end_of_turn_detection`（同样用 `threshold_level` 与 `timeout_ms`）。字段名坑：早期 preview（2025-05-01）写 `threshold: 0.01`/`timeout: 2`（浮点/秒，官方旧版文档页已下线，本条按早期经验保留），2025-10-01 及之后的版本是 `threshold_level`/`timeout_ms`——配错服务端可能静默忽略，按 api-version 对照 API Reference。Agent 模式可预置于 metadata `microsoft.voice-live.configuration`。生效核验：`session.updated` 回显 EOU 子对象 + `speech_stopped`→下一次 `speech_started` <3s 比例（误判完成率）下降。（官方 API Reference 原文核对）

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.85→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1461cc42
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-09-25→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Voice Live API Refer…；新增证据 官方文档/支持、官方文档/限定、官方文档/限定；引文改写｜状态 stale→active｜修订：EOU 嵌在 turn_detection、threshold_level 四档、原话"With a lower setting the probability the sentence is complete will be higher"、两个 model 的语言范围都核到。但"GA 2026-04-10"官方页没有标 GA（只是一个带日期的版本），"早期 preview 2025-05-01 写 threshold:0.01 / timeout:2"这一条官方文档已 404，无法核到；另外 2026-06-01-preview 新增了第三种 EOU 变体 smart_end_of_turn_detection，正文"model 二选一"需更新。｜校验 e94d3173
