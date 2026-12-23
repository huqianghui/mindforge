---
title: "Speech Out 层核心是 G2P 转换与发音控制体系"
id: speech-technology-stack-c04
tags:
  - wiki
  - claim
---

### Claim: Speech Out 层核心是 G2P 转换与发音控制体系
- **ID**：speech-technology-stack-c04
- **关于**：[[speech-technology-stack]]、[[grapheme-to-phoneme]]
- **关于关系**：[[grapheme-to-phoneme]] `part-of` [[speech-technology-stack]]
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
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：TTS pipeline 六层 G2P；官方文档仅确认 SSML phoneme 与 lexicon 并存

> TTS Pipeline 内部六层：Text Normalization → Lexicon Lookup → G2P → Prosody Prediction → Acoustic Model → Vocoder。发音控制三级优先级：SSML（局部 override）> Lexicon（全局规则）> G2P（兜底推断）。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 18aa5622
