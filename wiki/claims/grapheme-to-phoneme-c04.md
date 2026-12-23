---
title: "发音不可控只对纯 S2S 路线成立——Voice Live 混合式（Realtime 出文本 + Azure TTS）可以用 Lexicon 控制发音"
id: grapheme-to-phoneme-c04
tags:
  - wiki
  - claim
---

### Claim: 发音不可控只对纯 S2S 路线成立——Voice Live 混合式（Realtime 出文本 + Azure TTS）可以用 Lexicon 控制发音
- **ID**：grapheme-to-phoneme-c04
- **关于**：[[grapheme-to-phoneme]]
- **来源**：[[Speech-Out深入：从G2P到SSML]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/ai-services/speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-pronunciation)
  - 推断｜2026-04-30｜支持｜[[Speech-Out深入：从G2P到SSML]]
- **复核**：2026-11-07 修订——依据：依据：Azure 文档 https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-pronunciation 确认 SSML phoneme + Custom Lexicon；Azure/VoiceLive/Voice-Live系列04：GPT-Live-1对数字人方案的影响.md 第二节“混合式”可用 Realtime 当 Speech-LLM、再交给 Azure TTS

> **原论断**：G2P 控制能力决定 Voice Agent "做大之后会不会崩"
>
> **修订说明（2026-11-07 修订）**：“GPT-Realtime 发音不可控”只对纯 S2S 路线成立；Voice Live 混合式（Realtime 出文本 + Azure TTS）可同时用 Lexicon，应改为“选对路线即可拿回发音控制”
>
> 以下为原记录：
> Azure Speech 提供 Hybrid G2P + SSML + Custom Lexicon（高可控性）；GPT-Realtime 内嵌 G2P 不可控（只能文本层面 hack）。涉及人名/品牌名/多语言混合/专业领域时，必须选择有发音控制权的技术栈。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9f9f08ac
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 G2P 控制能力决定 Voice Agent "做大之后会不会崩"→发音不可控只对纯 S2S 路线成立——Voice Live 混合式（Realt…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 63b0c20a
