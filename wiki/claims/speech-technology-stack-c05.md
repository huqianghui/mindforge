---
title: "音频前处理链有严格执行顺序"
id: speech-technology-stack-c05
tags:
  - wiki
  - claim
---

### Claim: 音频前处理链有严格执行顺序
- **ID**：speech-technology-stack-c05
- **关于**：[[speech-technology-stack]]
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-30
- **最近更新**：2026-04-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：AEC ANS AGC VAD 顺序

> AEC → ANS → AGC+Limiter → VAD → 干净语音帧。AEC 在最前面（自适应滤波器需原始信号幅度），AGC 在 ANS 之后（避免放大噪声）。
