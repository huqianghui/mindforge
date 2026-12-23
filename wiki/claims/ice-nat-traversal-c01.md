---
title: "ICE / STUN / TURN 属于 WebRTC 而不属于数字人——纯语音 WS 四者全无，语音改走 WebRTC 则 ICE 必有、STUN / TURN 取决于服务端下发；不配 TURN 能通但无 relay 保底"
id: ice-nat-traversal-c01
tags:
  - wiki
  - claim
---

### Claim: ICE / STUN / TURN 属于 WebRTC 而不属于数字人——纯语音 WS 四者全无，语音改走 WebRTC 则 ICE 必有、STUN / TURN 取决于服务端下发；不配 TURN 能通但无 relay 保底
- **ID**：ice-nat-traversal-c01
- **关于**：[[ice-nat-traversal]]
- **来源**：[[Voice-Live系列16：传输层概念对齐]]
- **首次出现**：2026-10-08
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-08｜支持｜[[Voice-Live系列16：传输层概念对齐]]
  - 规范｜2026-10-08｜支持｜[RFC 8445 ICE](https://www.rfc-editor.org/rfc/rfc8445)
- **复核**：2026-11-16 确认——依据：来源 [[Voice-Live系列16：传输层概念对齐]]（2026-10-14 修订），修订后原文仍含本条的数字与结论

> 四种组合：语音 · WebSocket（无 ICE / STUN / TURN，443 WSS 通即可）；语音 · WebRTC（OpenAI Realtime 官方示例 `new RTCPeerConnection()` 不配 iceServers——连公网媒体服务器往往能通，但出站 UDP 被封即建连失败，无保底）；数字人 · WebRTC（Voice Live 默认，`session.updated` 的 `session.avatar.ice_servers` 下发一台兼做 STUN 的 TURN）；数字人 · WebSocket（avatar `output_protocol: websocket`，整条链路又没有 ICE）。Voice Live 语音也能经 `rtc.call.sdp.create` 走 WebRTC，但今天与 avatar 互斥（side-band control 下不支持 avatar）。判别指纹：麦克风 `getUserMedia` 两种模式都有，`new RTCPeerConnection` 只在数字人路径出现——webrtc-internals 里"有 getUserMedia、PeerConnections 为空"即纯语音会话。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.8（Microsoft Learn / RFC 查证 + 系列01 上行 WebRTC 实测；Voice Live 语音 WebRTC 是否下发 TURN 未查证）→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e40d7dc0
