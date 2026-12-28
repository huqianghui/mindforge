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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 推断｜2026-09-19｜支持｜[[Voice-Live系列01：Agent实现架构]]
  - 推断｜2026-09-19｜支持｜[[Voice-Live系列05：两类数字人头像]]
  - 推断｜2026-09-19｜支持｜[[Voice-Live系列07：重复致谢排查]]
  - 官方文档｜2026-12-28｜支持｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜默认 AEC 参考为服务端内部音频，假设客户端即时播放
  - 官方文档｜2026-12-28｜限定｜[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)｜avatar 输出协议可选 websocket / webrtc，默认 webrtc
- **复核**：2026-12-28 修订——依据：[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)、[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)

> "双通道两条路径职责严格解耦"的术语精确化：avatar 模式下默认（`output_protocol` 缺省为 webrtc）全部输出（音频+视频）统一走 WebRTC 保证 AV 同步（也可显式改成 websocket 下发，见本页 c12），WS 只承载上行麦克风与控制面；**媒体面始终 browser↔Azure 直连、控制面始终经后端**——uplink 音频 WebRTC 化后，后端是收缩为"纯控制面"而非被绕过（弱网收益判断依据）。传输层对两类数字人头像完全相同（同一 ICE/SDP 握手、H.264）：系列03 的 ICE 门控与预热占位策略对 photo 头像直接复用，photo 逐帧生成发生在 Azure 侧 GPU、不引入客户端时序新环节。代价面（VL07 生产实证）：音频播放路径分叉（WS audio delta vs WebRTC 视频流音轨）导致服务端 AEC 参考信号失配——双通道架构的副作用，需 Live-Reference AEC 补偿。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f973910a
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-09-25→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 修订——依据：[How to use the Voice…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：AEC 默认参考与"播放延迟超 2 秒质量下降"已被官方文档证实，Live-Reference AEC 修法仍在；但"avatar 全部输出统一走 WebRTC"只是默认，API 现明确提供 `output_protocol: websocket`，需加限定。｜校验 5b9bbdc0
