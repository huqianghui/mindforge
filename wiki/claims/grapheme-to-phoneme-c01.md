---
title: "G2P 有三种实现方式，工程最常用 Hybrid 方案"
id: grapheme-to-phoneme-c01
tags:
  - wiki
  - claim
---

### Claim: G2P 有三种实现方式，工程最常用 Hybrid 方案
- **ID**：grapheme-to-phoneme-c01
- **关于**：[[grapheme-to-phoneme]]
- **来源**：[[Speech-Out深入：从G2P到SSML]]
- **首次出现**：2026-04-30
- **最近更新**：2026-04-30
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：G2P hybrid explicit implicit

> 显式 G2P（独立模块输出 phoneme，可控性强但增加延迟）、隐式 G2P（End-to-End TTS 内部完成，如 VITS/Tacotron，简单但发音不可控）、Hybrid（规则+字典+fallback G2P，最常见的工程选择）。
