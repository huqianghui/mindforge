---
title: "WebSocket 是控制总线，WebRTC 是实时传输通道"
id: realtime-protocol-selection-c01
tags:
  - wiki
  - claim
---

### Claim: WebSocket 是控制总线，WebRTC 是实时传输通道
- **ID**：realtime-protocol-selection-c01
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-11-22
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[Voice Live API with WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)：SDP 经 WebSocket 控制通道交换后音频走 WebRTC RTP 媒体轨，非音频事件另走控制通道（另有 HTTP 信令模式，不保留 WS）

> WebSocket：TCP 传输层、双向消息通道、可靠但可能 delay、载荷为 JSON 事件和控制指令。WebRTC：UDP（SRTP/SCTP）、超低延迟容忍丢包、载荷为音频帧/视频帧、原生集成浏览器音频处理链（AEC/AGC/NS）。在 Voice Live 中 WebSocket 负责信令 + 会话控制，WebRTC 负责音频/视频媒体流。
