---
title: "媒体面/控制面的术语精确化与双通道的代价面——uplink 音频 WebRTC 化后后端收缩为\"纯控制面\"；音频播放路径分叉导致服务端 AEC 参考失配"
id: realtime-protocol-selection-c08
tags:
  - wiki
  - claim
---

### Claim: 媒体面/控制面的术语精确化与双通道的代价面——uplink 音频 WebRTC 化后后端收缩为"纯控制面"；音频播放路径分叉导致服务端 AEC 参考失配
- **ID**：realtime-protocol-selection-c08
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]（2026-09 双通道章节修订）、[[Voice-Live系列05：两类数字人头像]]、[[Voice-Live系列07：重复致谢排查]]
- **首次出现**：2026-09-19
- **最近更新**：2026-09-25
- **置信度**：0.75
- **状态**：active

> "双通道两条路径职责严格解耦"的术语精确化：avatar 模式下全部输出（音频+视频）统一走 WebRTC 保证 AV 同步，WS 只承载上行麦克风与控制面；**媒体面始终 browser↔Azure 直连、控制面始终经后端**——uplink 音频 WebRTC 化后，后端是收缩为"纯控制面"而非被绕过（弱网收益判断依据）。传输层对两类数字人头像完全相同（同一 ICE/SDP 握手、H.264）：系列03 的 ICE 门控与预热占位策略对 photo 头像直接复用，photo 逐帧生成发生在 Azure 侧 GPU、不引入客户端时序新环节。代价面（VL07 生产实证）：音频播放路径分叉（WS audio delta vs WebRTC 视频流音轨）导致服务端 AEC 参考信号失配——双通道架构的副作用，需 Live-Reference AEC 补偿。
