---
title: "WebSocket 传音频有五个结构性缺陷"
id: realtime-protocol-selection-c04
tags:
  - wiki
  - claim
---

### Claim: WebSocket 传音频有五个结构性缺陷
- **ID**：realtime-protocol-selection-c04
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-05-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：WebSocket 音频 队头阻塞 AEC

> ① TCP 队头阻塞导致延迟抖动；② 丢包重传带来延迟尖峰；③ 无法利用浏览器 AEC/NS 音频处理链；④ 无 RTP timestamp 同步机制（无法 AV sync）；⑤ TCP 带宽和延迟不适合视频（无法支持 Avatar）。这些缺陷在 prototype 阶段可接受，进入 production + avatar + low-latency 场景时成为瓶颈。
