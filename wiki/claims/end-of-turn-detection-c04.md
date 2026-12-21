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
- **最近更新**：2026-09-25
- **置信度**：0.85
- **状态**：active

> EOU 不是独立 session 字段，三种 VAD 类型都能挂。`threshold_level`：low/medium/high/default（default=medium；官方原话 "With a lower setting the probability the sentence is complete will be higher"——low 手快、high 保守）；`model` 二选一：`semantic_detection_v1` 仅英语、multilingual 十种语言，其他语言被忽略等于没配。字段名坑：早期 preview（2025-05-01）写 `threshold: 0.01`/`timeout: 2`（浮点/秒），GA 2026-04-10 是 `threshold_level`/`timeout_ms`——配错服务端可能静默忽略，按 api-version 对照 API Reference。Agent 模式可预置于 metadata `microsoft.voice-live.configuration`。生效核验：`session.updated` 回显 EOU 子对象 + `speech_stopped`→下一次 `speech_started` <3s 比例（误判完成率）下降。（官方 API Reference 原文核对）
