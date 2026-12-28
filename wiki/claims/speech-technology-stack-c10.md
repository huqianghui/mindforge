---
title: "AEC 的参考信号从哪来是数字人场景的隐藏维度——服务端默认参考失配，需 Live-Reference AEC"
id: speech-technology-stack-c10
tags:
  - wiki
  - claim
---

### Claim: AEC 的参考信号从哪来是数字人场景的隐藏维度——服务端默认参考失配，需 Live-Reference AEC
- **ID**：speech-technology-stack-c10
- **关于**：[[speech-technology-stack]]
- **来源**：[[Voice-Live系列07：重复致谢排查]]
- **首次出现**：2026-09-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列07：重复致谢排查]]
  - 官方文档｜2026-09-24｜支持｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜server_echo_cancellation 默认假设收到即播放；数字人音频走 WebRTC 音轨，推出参考失配
  - 官方文档｜2026-12-28｜支持｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜默认参考为服务端内部音频，播放延迟超 2 秒质量受影响；client + 2 声道为 Live-Reference AEC
  - 官方文档｜2026-12-28｜限定｜[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)｜该能力在参考页标预览、需 client_ec_reference 功能开关；与 how-to 页"2026-07-15 起可用"表述不一致
- **复核**：2026-12-28 修订——依据：[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)、[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)

> `server_echo_cancellation` 默认用服务端自发音频作参考、并假设客户端即时播放（播放延迟 >2s 质量下降）；带 avatar 时用户实际听到的是 WebRTC 视频流音轨而非 WebSocket audio delta——路径与时序都对不上，导致数字人语音被麦克风拾回、转写成"复述自己的话"再触发开轮。修法：Live-Reference AEC（`reference_source: client` + `channels: 2`，客户端把实际播放的音频作第二声道上传作参考；how-to 页称 API 2026-07-15 起可用，参考页仍标预览并要求 `client_ec_reference` 功能开关）。它是"听"关的 Speech 层参数，与编排层修法（线性轮次）正交可同时做——本页"音频前处理链 AEC→ANS→AGC→VAD 严格顺序"Claim 补上"参考信号来源"维度。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cfb76e70
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-09-25→2026-12-28；复核 （无）→2026-12-28 修订——依据：[How to use the Voice…；新增证据 官方文档/支持、官方文档/限定；引文改写｜状态 stale→active｜修订：默认参考、2 秒假设、`reference_source: client` + `channels: 2` 全部被官方文档逐字证实；需更新的是可用状态说明——how-to 页称 2026-07-15 起可用，API 参考页仍标预览并要求 `client_ec_reference` 功能开关。｜校验 f012005a
