---
title: "Lexicon 是 G2P 的 Override 层而非普通词典"
id: grapheme-to-phoneme-c02
tags:
  - wiki
  - claim
---

### Claim: Lexicon 是 G2P 的 Override 层而非普通词典
- **ID**：grapheme-to-phoneme-c02
- **关于**：[[grapheme-to-phoneme]]
- **来源**：[[Speech-Out深入：从G2P到SSML]]
- **首次出现**：2026-04-30
- **最近更新**：2026-04-30
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/ai-services/speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-pronunciation)
  - 推断｜2026-04-30｜支持｜[[Speech-Out深入：从G2P到SSML]]
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Lexicon override phoneme；Azure 文档 https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-pronunciation 与之相容，但未规定优先级

> Custom Lexicon 在 G2P 之前介入，对命中词直接返回预定义 phoneme，跳过 G2P 推断。本质是"接管 G2P 对特定词汇的决策权"。SSML `<phoneme>` 标签是局部 override，Lexicon 是全局规则，G2P 是兜底推断——三者构成层级化发音控制体系。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 813f8be5
