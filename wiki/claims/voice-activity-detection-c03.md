---
title: "Silero VAD 实现轻量级高效 VAD"
id: voice-activity-detection-c03
tags:
  - wiki
  - claim
---

### Claim: Silero VAD 实现轻量级高效 VAD
- **ID**：voice-activity-detection-c03
- **关于**：[[voice-activity-detection]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-22
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[Silero VAD README](https://github.com/snakers4/silero-vad)：JIT 模型约 2MB，30+ ms 音频块单 CPU 线程处理不到 1ms，MIT 许可

> 2MB 模型，< 1ms per 32ms audio chunk，实现 IDLE-LISTENING-PROCESSING-SPEAKING 状态机，支持 barge-in。
