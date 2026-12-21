---
title: "完整 Voice Agent 打断需要 6 个必要组件协同"
id: voice-activity-detection-c06
tags:
  - wiki
  - claim
---

### Claim: 完整 Voice Agent 打断需要 6 个必要组件协同
- **ID**：voice-activity-detection-c06
- **关于**：[[voice-activity-detection]]
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-04-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Interrupt Controller Backchannel；系列06/08 为后续篇无矛盾

> 6 个组件：Interrupt Controller（判断是否应打断）、Streaming ASR（实时转写区分意图）、Backchannel Filter（过滤"嗯/ok"等非打断信号）、可中断 TTS 流（mid-stream 停止）、Turn State Machine（IDLE→LISTENING→THINKING→SPEAKING→INTERRUPTED）、Latency 控制（ASR+网络+TTS 缓冲综合管理）。仅靠 Realtime API + Semantic VAD 不足以实现自然对话打断。
