---
title: "VAD barge-in 支持对自然对话体验至关重要"
id: speech-technology-stack-c03
tags:
  - wiki
  - claim
---

### Claim: VAD barge-in 支持对自然对话体验至关重要
- **ID**：speech-technology-stack-c03
- **关于**：[[speech-technology-stack]]、[[voice-activity-detection]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-22
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[Silero VAD README](https://github.com/snakers4/silero-vad)：JIT 模型约 2MB，30+ ms 音频块单 CPU 线程处理不到 1ms

> 用户说话时打断 Agent 语音输出。Silero VAD（2MB 模型，< 1ms per 32ms audio chunk）实现 IDLE-LISTENING-PROCESSING-SPEAKING 状态机。
