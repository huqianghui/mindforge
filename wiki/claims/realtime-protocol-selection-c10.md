---
title: "RTP / RTCP 与 UDP 的分工及弱网失效链——UDP 决定包怎么送到，RTP 决定包里是什么、何时播、丢了怎么知道；\"丢了就丢了\"是抖动缓冲 + FEC + 按需 NACK 而非放任；抖动缓冲 < RTT 时 NACK 迟到→GOP 报废，码率自适应调带宽不调包数；音视频同车则胖视频饿死音频；WebSocket 传 PCM 无 RTP 头，抖动直接变延迟累积"
id: realtime-protocol-selection-c10
tags:
  - wiki
  - claim
---

### Claim: RTP / RTCP 与 UDP 的分工及弱网失效链——UDP 决定包怎么送到，RTP 决定包里是什么、何时播、丢了怎么知道；"丢了就丢了"是抖动缓冲 + FEC + 按需 NACK 而非放任；抖动缓冲 < RTT 时 NACK 迟到→GOP 报废，码率自适应调带宽不调包数；音视频同车则胖视频饿死音频；WebSocket 传 PCM 无 RTP 头，抖动直接变延迟累积
- **ID**：realtime-protocol-selection-c10
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[Voice-Live系列10：ICE、STUN与TURN]]、[[Voice-Live系列12：数字人弱网表现]]
- **首次出现**：2026-09-30
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 本人实测｜2026-09-30｜支持｜[[Voice-Live系列10：ICE、STUN与TURN]]｜步骤：getStats 真机实测 RTP / RTCP 统计
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列12：数字人弱网表现]]
  - 规范｜2026-09-30｜支持｜[RFC 3550 RTP](https://www.rfc-editor.org/rfc/rfc3550)
  - 规范｜2026-09-30｜支持｜[RFC 4585 RTCP Feedback](https://www.rfc-editor.org/rfc/rfc4585)
  - 规范｜2026-12-28｜支持｜[RFC 7587 Opus RTP](https://www.rfc-editor.org/rfc/rfc7587)｜rtpmap 时钟恒 48000、声道数写 2；stereo / useinbandfec / maxaveragebitrate 为 fmtp 参数
  - 规范｜2026-12-28｜支持｜[RFC 8834 WebRTC 媒体传输](https://www.rfc-editor.org/rfc/rfc8834)｜RTP/RTCP 复用须在信令中协商，强制 SRTP/SRTCP
  - 官方文档｜2026-12-28｜支持｜[Voice Live API with WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)｜WebRTC 丢包不等重传，WebSocket 的 TCP 会等重传
- **复核**：2026-12-28 确认——依据：[RFC 7587 Opus RTP](https://www.rfc-editor.org/rfc/rfc7587)、[RFC 8834 WebRTC 媒体传输](https://www.rfc-editor.org/rfc/rfc8834)、[Voice Live API with WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)

> RTP（RFC 3550）是承载音视频本身的应用层协议，不负责送达（那是 UDP 的事），负责"让对方知道这段字节是什么、该什么时候播"：12 字节起的头含 sequence number（发现丢包与乱序，只"发现"不自动重传）、timestamp（采样时钟，抖动缓冲靠它对齐）、payload type（Opus / H.264 / VP8）、SSRC（区分同连接的音频轨与视频轨）、marker（一帧最后一个包）；成对的 RTCP 由接收端周期报告丢包率 / 抖动 / RTT，发送端据此调码率或触发关键帧，NACK 与 PLI 也是 RTCP 消息；WebRTC 默认 RTP/RTCP 复用同一 UDP 端口并强制 DTLS-SRTP。本页 05 月"WebSocket 传音频五缺陷"Claim 的机制续证：WS 那条管道把 PCM 字节直接放进 WebSocket 帧，没有 RTP 头、没有时间戳对齐与丢包恢复，全靠 TCP 保序，抖动直接变成延迟累积；数字人那条 WebRTC 管道里音视频都是 RTP 包（这也是 avatar 模式下 WS 上看不到 `response.audio.delta` 的原因）。"丢了就丢了"的准确说法是**放弃"全部到达且有序"换"到了的立刻能用"**：抖动缓冲吸收乱序与抖动、FEC 用冗余包就地恢复、按需 NACK 只对来得及的帧请求重传，要避开的是 TCP 队头阻塞。**弱网失效链**（系列12 实测）：接收端抖动缓冲目标是 Chrome 按到达抖动、帧大小波动与 RTT 运行时算出的（实测约 369 ms，取向低延迟），服务端没有任何对应参数；RTT 609 ms > 369 ms 时 NACK 重传回来已过播放时刻、整帧丢弃，H.264 P 帧依赖前帧则整个 GOP 不可解——1080p 一帧 5 个以上 RTP 包（载荷约 1200 字节）丢一个即死、0 fps 却仍吃约 1 Mbps，512×512 一帧 1~2 包照播；REMB 码率自适应只改"每秒多少比特"这一个旋钮，不改分辨率 / 帧率 / GOP / 抖动缓冲，所以**自适应回答的是"管子够不够粗"，1080p 遇到的是"信拆成几页寄、丢一页补寄来不及"**。音频与视频同一条传输时胖视频把管道占满、音频包跟着丢和迟到（3% 丢包下 31% 原始补偿率，关视频轨后 2.5%）。编解码侧：Opus 在 RTP / SDP 里永远写 48000（RFC 7587 时钟标签），内部按内容选带宽档（NB 8k / WB 16k / SWB 24k / FB 48k），"Opus 48 kHz"与"该不该用 16 kHz"不是同一个问题；值得质疑的是协商成立体声约 130 kbps（人头是单声道源，常规语音 Opus 24~48 kbps），浏览器可在 offer fmtp 请求 `stereo=0` / `useinbandfec=1` / `maxaveragebitrate`，发送端通常尊重——与被忽略的 `b=AS` 不是同一机制。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、规范/支持、规范/支持｜等级 （无）→已验证；置信度 0.85（RFC 3550 / 4585 核对 + getStats 真机实测）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 73fe1447
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-10-02→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[RFC 7587 Opus RTP](h…；新增证据 规范/支持、规范/支持、官方文档/支持｜状态 stale→active｜确认：RFC 原文逐项支持协议层论断（RTP 头字段、RTCP 反馈 NACK/PLI、Opus 时钟标签恒 48000 且 SDP 声明 2 声道、stereo / useinbandfec / maxaveragebitrate 参数、强制 SRTP、RTP/RTCP 复用）；官方 WebRTC 文档也表述了"丢包不等重传 vs TCP 等重传"。｜校验 c3b4c61b
