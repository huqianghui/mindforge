---
title: "VAD 与关键词唤醒（KWS）是互补不可替代的两种技术"
id: voice-activity-detection-c07
tags:
  - wiki
  - claim
---

### Claim: VAD 与关键词唤醒（KWS）是互补不可替代的两种技术
- **ID**：voice-activity-detection-c07
- **关于**：[[voice-activity-detection]]
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-04-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：VAD KWS 互补

> VAD 检测"有无人声"（逐帧二值），KWS 检测"是否说了特定词"（事件触发）。VAD 无法替代 KWS——只用 VAD 会导致任何环境对话触发系统，功耗爆炸和隐私泄露。典型语音助手流水线：KWS（超低功耗 DSP 持续监听）→ VAD + ASR（主 CPU 激活后）→ Semantic VAD（云端判断说完没）。
