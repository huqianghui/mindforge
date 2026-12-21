---
title: "Voice Live API 采用 WebSocket + WebRTC 双通道架构"
id: voice-live-agent-c07
tags:
  - wiki
  - claim
---

### Claim: Voice Live API 采用 WebSocket + WebRTC 双通道架构
- **ID**：voice-live-agent-c07
- **关于**：[[voice-live-agent]]
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-11-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 修订——依据：[Voice Live WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)、[Voice Live API reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)（11-22 loop-revalidate 取证，用户裁决写回）

> WebSocket 是控制面（会话配置、事件、文本、工具调用），WebRTC 是媒体面（低延迟音视频），两条通道职责解耦。信令有两种：SDP 可以经 WebSocket 控制通道交换，也可以走 HTTP 端点交换——HTTP 信令在 SDP 交换后即关闭、没有常驻 WebSocket，数字人场景暂不支持这种 side-band 方式。数字人场景里 WebRTC 只承载 avatar 下行，麦克风上行与 VAD 仍走 WebSocket，且 `output_protocol` 可以改成 websocket 让数字人也经 WebSocket 下发；要让音频也全部走 WebRTC，用的是 `voice-live/realtime/calls` 这一路。所以"WebSocket 建控制面 → 经 WebSocket 交换 SDP → 建 PeerConnection"只是其中一种建连时序。
