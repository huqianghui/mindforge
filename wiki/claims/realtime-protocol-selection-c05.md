---
title: "协议选型决策框架——场景驱动而非技术偏好"
id: realtime-protocol-selection-c05
tags:
  - wiki
  - claim
---

### Claim: 协议选型决策框架——场景驱动而非技术偏好
- **ID**：realtime-protocol-selection-c05
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-05-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-22｜支持｜[[WebSocket与WebRTC深度对比]]
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：协议选型 WebSocket WebRTC 阈值为经验值

> 只用 WebSocket 的条件：prototype/内部 demo、延迟要求 > 500ms、不需浏览器音频处理、防火墙严格限 UDP、无视频。引入 WebRTC 的条件：端到端延迟 < 300ms、需浏览器 AEC/NS/AGC、需音视频同步（Avatar）、需 P2P/SFU 拓扑、生产环境高音质要求。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a60e310c
