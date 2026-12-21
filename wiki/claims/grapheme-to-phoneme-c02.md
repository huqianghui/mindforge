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
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Lexicon override phoneme；Azure 文档 https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-pronunciation 与之相容，但未规定优先级

> Custom Lexicon 在 G2P 之前介入，对命中词直接返回预定义 phoneme，跳过 G2P 推断。本质是"接管 G2P 对特定词汇的决策权"。SSML `<phoneme>` 标签是局部 override，Lexicon 是全局规则，G2P 是兜底推断——三者构成层级化发音控制体系。
