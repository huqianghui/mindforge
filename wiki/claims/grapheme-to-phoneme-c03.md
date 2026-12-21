---
title: "Realtime 场景应构建 Pronunciation Control Layer 而非依赖 SSML"
id: grapheme-to-phoneme-c03
tags:
  - wiki
  - claim
---

### Claim: Realtime 场景应构建 Pronunciation Control Layer 而非依赖 SSML
- **ID**：grapheme-to-phoneme-c03
- **关于**：[[grapheme-to-phoneme]]
- **来源**：[[Speech-Out深入：从G2P到SSML]]
- **首次出现**：2026-04-30
- **最近更新**：2026-04-30
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Pronunciation Control Layer SSML streaming

> SSML + Streaming 天然冲突（XML 要完整结构，streaming 是 token 流）；LLM 不会稳定生成 SSML。正确方案：LLM 和 TTS 之间构建 Pronunciation Control Layer（Text Normalization → Lexicon Match → Phoneme Override → Fallback），80% 发音问题来自 20% 的词。
