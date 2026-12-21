---
title: "数字人也可以只走 WebSocket——avatar `output_protocol: websocket` 把音视频合成一路分片 MP4 经 `response.video.delta` 下发、整条链路无 ICE；\"UDP 不可用 → 只用 WS\"从\"放弃数字人\"变为\"数字人改 WS 下发\"，代价是 TCP 队头阻塞、约多 30% 流量、前端改 MSE"
id: realtime-protocol-selection-c12
tags:
  - wiki
  - claim
---

### Claim: 数字人也可以只走 WebSocket——avatar `output_protocol: websocket` 把音视频合成一路分片 MP4 经 `response.video.delta` 下发、整条链路无 ICE；"UDP 不可用 → 只用 WS"从"放弃数字人"变为"数字人改 WS 下发"，代价是 TCP 队头阻塞、约多 30% 流量、前端改 MSE
- **ID**：realtime-protocol-selection-c12
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]]
- **首次出现**：2026-10-14
- **最近更新**：2026-10-16
- **置信度**：0.75（GSA 开启的同一台机器实测一次 25 秒会话；弱网表现、端到端延迟、打断停止速度未测）
- **状态**：active
- **反驳**：[[voice-live-agent-c20]] — 第 ⑦ 条兜底不必重建不带 avatar 的会话：avatar 可设 output_protocol 为 websocket，UDP 不可用时数字人仍能保留（冲突 #1）

> 实测：`session.updated` 回显 `ice_servers: null`、`output_protocol: "websocket"`；下行事件 `response.video.delta`（`codec: "h264"`），delta 是 base64 编码的**分片 MP4**（开头 `ftyp iso5`），可直接拼接；视频 h264 1920×1080 25 fps 约 2.16 Mbps，音频 AAC 16 kHz 单声道约 17 kbps **与视频在同一个 MP4 里**、没有单独的 `response.audio.delta`；拼接后时长与经过时间一致，首个分片在会话建立后约 0.9 秒到达。代价：base64 + JSON 包装让原始约 6.7 MB 变约 8.7 MB（+30%，1080p 线路上约 2.8 Mbps，可配合降分辨率/码率）；TCP 丢包有队头阻塞，没有 WebRTC 的抖动缓冲、NACK、FEC 与发送端码率自适应；播放改用 `MediaSource` + `SourceBuffer` 追加 fMP4，声音也从这一路出来，现有 WebRTC 音轨链路要改。对本页选型框架的意义：WebRTC 的价值（弱网韧性、按实时速度推送）依然成立，所以**默认走 WebRTC、建连失败才降级到 WS 下发**，而不是反过来；"限 UDP → 只用 WS"这条条件的适用对象从纯语音扩展到数字人。为什么 WS 在企业安全客户端下不受影响：TCP 一条连接只对一个对端，本来就是一对一，端口语义被改也碰不到它（见 [[ice-nat-traversal]] 的端口钉死 Claim）。
