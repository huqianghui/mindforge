---
title: "语音输入产品经历三代范式演进——从准确转录到智能听写"
id: speech-technology-stack-c07
tags:
  - wiki
  - claim
---

### Claim: 语音输入产品经历三代范式演进——从准确转录到智能听写
- **ID**：speech-technology-stack-c07
- **关于**：[[speech-technology-stack]]、[[intelligent-dictation]]
- **关于关系**：[[speech-technology-stack]] `produces` [[intelligent-dictation]]
- **来源**：[[Typeless深度解析]]
- **首次出现**：2026-05-20
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-07｜支持｜[superwhisper.com/benchmarks/wispr-flow-raw](https://superwhisper.com/benchmarks/wispr-flow-raw)
  - 推断｜2026-05-20｜支持｜[[Typeless深度解析]]
- **复核**：2026-11-07 修订——依据：依据：同 15，第三方基准 https://superwhisper.com/benchmarks/wispr-flow-raw ；三代范式为框架判断

> **修订说明（2026-11-07 修订）**：同 15，去掉 WER 7.6% 单一数字，三代范式保留
>
> 以下为原记录：
> 第一代 Accurate Transcription（Azure Speech、Google STT——WER 优化）→ 第二代 Smart Transcription（Whisper、AssemblyAI——更好的标点/段落/多语言）→ 第三代 Intelligent Dictation（Typeless、Wispr Flow——LLM 后处理、语义重组、场景适配）。底层 ASR 已"够用"（Whisper WER 7.6%），产品差异化在 L2-L6 上层。

> 2026-12-23 合并重复 Claim：intelligent-dictation-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 08617c5f
- 2026-12-23 13:04｜Claude Code（合并重复）｜引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 a8de5b4f
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 313ceaf2
