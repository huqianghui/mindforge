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
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> `server_echo_cancellation` 默认用服务端自发音频作参考、并假设客户端即时播放（播放延迟 >2s 质量下降）；带 avatar 时用户实际听到的是 WebRTC 视频流音轨而非 WebSocket audio delta——路径与时序都对不上，导致数字人语音被麦克风拾回、转写成"复述自己的话"再触发开轮。修法：Live-Reference AEC（`reference_source: client` + `channels: 2`，客户端把实际播放的音频作第二声道上传作参考）。它是"听"关的 Speech 层参数，与编排层修法（线性轮次）正交可同时做——本页"音频前处理链 AEC→ANS→AGC→VAD 严格顺序"Claim 补上"参考信号来源"维度。
