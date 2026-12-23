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
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-30｜支持｜[[Speech-Out深入：从G2P到SSML]]
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Pronunciation Control Layer SSML streaming

> SSML + Streaming 天然冲突（XML 要完整结构，streaming 是 token 流）；LLM 不会稳定生成 SSML。正确方案：LLM 和 TTS 之间构建 Pronunciation Control Layer（Text Normalization → Lexicon Match → Phoneme Override → Fallback），80% 发音问题来自 20% 的词。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 026a8d50
