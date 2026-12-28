---
title: "Voice Live 的一组不一致是三条产品线的拼接缝——输入默认 24 kHz 是 Realtime 协议继承而非语音工程选择，WS 不收 Opus、WebRTC 模式不带 avatar 同一根源；对照 OpenAI Realtime 浏览器走 WebRTC Opus 弱网天然好，本方案更吃网络正因为数字人"
id: voice-live-agent-c21
tags:
  - wiki
  - claim
---

### Claim: Voice Live 的一组不一致是三条产品线的拼接缝——输入默认 24 kHz 是 Realtime 协议继承而非语音工程选择，WS 不收 Opus、WebRTC 模式不带 avatar 同一根源；对照 OpenAI Realtime 浏览器走 WebRTC Opus 弱网天然好，本方案更吃网络正因为数字人
- **ID**：voice-live-agent-c21
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]（2026-09-30 新增 4.5.1 / 4.5.2）
- **首次出现**：2026-09-30
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列01：Agent实现架构]]
  - 本人实测｜2026-09-30｜旁证｜[[Voice-Live系列01：Agent实现架构]]｜n=2（16 kHz 降采样 A/B），只支撑降采样一点
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列01：Agent实现架构]]｜文章自标：微软未公开说明，基于文档与观察行为推断
  - 官方文档｜2026-12-28｜支持｜[Voice Live API reference 2026-04-10](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-04-10)｜输入格式 Allowed Values 只有 pcm16、g711_ulaw、g711_alaw（无 Opus）；input_audio_sampling_rate default 24000 for pcm16；另 [How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)：支持值 16000 与 24000
  - 官方文档｜2026-12-28｜支持｜[Voice Live API with WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)｜原句：Avatar configurations are currently unsupported with side-band control。"三条产品线拼接"的解读官方未说明原因，仍是推断
- **复核**：2026-12-28 确认——依据：[Voice Live API reference 2026-04-10](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-04-10)、[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)、[Voice Live API with WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)

> 三条不一致——"Speech SDK 收 Opus 而 Voice Live 不收""输入默认 24 kHz 而识别器原生 16 kHz""浏览器 WebRTC 模式能压缩却带不了数字人"——不是技术上的奇怪，是产品拼接的缝。Voice Live 由四块不同出身粘成：会话与事件协议来自 **OpenAI Realtime API**（为后端与电话集成设计：WebSocket、JSON、base64、pcm16 / G.711、24 kHz 默认）；识别 / VAD / 降噪 / TTS 来自 **Azure Speech 服务**（自有 SDK 面向客户端、收压缩输入、识别管线原生 16 kHz）；数字人来自 **Speech 的 TTS Avatar**（独立 WebRTC 媒体管线：avatar 媒体服务器 + ACS 中继，信令借道会话 WS，只出不进）；**Voice Live WebRTC 模式**（2026 新加，音频双向走 RTP、事件走 data channel）是另一条独立管线。读法：不收 Opus 是事件协议要与 Realtime 客户端兼容、音频枚举跟着 Realtime 走；24 kHz 默认同一根源（`pcm16` 在 Realtime 协议里定义上就是 24 kHz，.NET SDK 原话 "default sampling rate (24kHz)"，输入输出同一枚举、单改输入破坏对称）；WebRTC 模式不支持 avatar 是数字人自己有一条 WebRTC 管线、新模式是另一条、两条还没合并（官方 "Avatar configurations are currently unsupported with side-band control" 的 currently 表明微软自己也当待办）；浏览器直连数字人就得用为后端设计的 WS 上传 PCM 麦克风。对原生多模态模型（`gpt-realtime` / `gpt-live`）24 kHz 是对的（音频直接作 token 进出、模型在 24 kHz 上训练、合成自然度靠 12 kHz 以内高频）；级联配置（如 `gpt-5-mini`）输入先过 Azure 语音转文字、原生 16 kHz，多传的那段 Azure 自己丢掉——`input_audio_sampling_rate` 只接受 16000 / 24000 本身就说明 Azure 清楚级联用户不需要 24 kHz。对照 OpenAI 自己的 Realtime：WebSocket 给后端与电话（pcm16 / G.711 base64），WebRTC 给浏览器与移动端（Opus 几十 kbps、无视频），弱网表现天然好；本方案比 OpenAI 默认形态更吃网络正是因为数字人——上行被迫 WS 传 PCM、下行多一条 1080p 视频轨。时间线上是过渡态：先用 Realtime 协议把 Speech 能力与数字人挂上，再补面向浏览器的 WebRTC 模式，最后一步才是把数字人接进新模式。若将来换成原生音频模型，输入降 16 kHz 的结论要重新评估。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、本人实测/旁证｜等级 （无）→待验证；置信度 0.75（基于文档与观察行为的推断，文章自标微软未公开说明；16 kHz 降采样已 A/B 实测）→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2c58a552
- 2026-12-28 13:45｜/revalidate｜最近更新 2026-10-02→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Voice Live API refer…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：三个事实（WS 输入只有 pcm16 / G.711、默认 24 kHz 且只接受 16000 / 24000、WebRTC side-band 下 avatar 仍不支持）由官方文档确认；"三条产品线拼接"仍是推断｜校验 93811be6
