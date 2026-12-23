---
title: "SDP 是\"协商格式\"而非通信协议，WebSocket 是其传输渠道"
id: realtime-protocol-selection-c02
tags:
  - wiki
  - claim
---

### Claim: SDP 是"协商格式"而非通信协议，WebSocket 是其传输渠道
- **ID**：realtime-protocol-selection-c02
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-05-24
- **最近核实**：2026-05-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-22｜支持｜[[WebSocket与WebRTC深度对比]]
  - 规范｜2026-05-22｜支持｜[RFC 8866 SDP](https://www.rfc-editor.org/rfc/rfc8866)
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：SDP 信令 RFC；系列16 与之一致

> SDP（Session Description Protocol）描述媒体类型、编解码器、网络地址和传输协议。WebRTC 标准本身不定义信令通道——SDP 是"合同内容"，WebSocket 是"传递合同的快递"，RTP 是"实际交付"。类比：SDP = 怎么合作，WebSocket = 把协议送达，RTP = 真正干活。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 211d65ab
