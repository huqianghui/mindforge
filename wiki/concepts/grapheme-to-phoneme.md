---
title: "Grapheme-to-Phoneme（G2P）"
created: "2026-04-30"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - speech
  - TTS
  - G2P
  - phoneme
  - voice-agent
aliases:
  - "G2P"
  - "G2P 转换"
  - "字素到音素转换"
related:
  - "[[speech-technology-stack]]"
  - "[[voice-live-agent]]"
  - "[[turn-taking]]"
  - "[[cascaded-pipeline]]"
---

# Grapheme-to-Phoneme（G2P）

## 摘要

G2P（Grapheme-to-Phoneme）是 TTS（文本转语音）流水线中从书写符号（Grapheme，字位）到发音单元（Phoneme，音位）的映射转换。其存在的根本原因是**书写和发音之间没有一一对应关系**——英语中 `phone` 的 `ph` → `/f/`、`read` 可读 `/riːd/` 或 `/rɛd/`。

G2P 在 TTS Pipeline 中位于 Text Normalization 之后、Acoustic Model 之前，与 Lexicon（发音词典）共同负责将文本转换为 phoneme 序列。在 Realtime Voice Agent 场景中，G2P 面临流式处理 chunk 边界、延迟瓶颈、韵律上下文依赖三大挑战。工程上推荐构建独立的 Pronunciation Control Layer（Text Normalization + Lexicon Match + Phoneme Override + Fallback），而非依赖 LLM 直接输出 SSML。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[grapheme-to-phoneme-c01]] G2P 有三种实现方式，工程最常用 Hybrid 方案（待验证 · active）
- [[grapheme-to-phoneme-c02]] Lexicon 是 G2P 的 Override 层而非普通词典（可用 · active）
- [[grapheme-to-phoneme-c03]] Realtime 场景应构建 Pronunciation Control Layer 而非依赖 SSML（待验证 · active）
- [[grapheme-to-phoneme-c04]] 发音不可控只对纯 S2S 路线成立——Voice Live 混合式（Realtime 出文本 + Azure TTS）可以用 Lexicon 控制发音（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[speech-technology-stack-c04]] Speech Out 层核心是 G2P 转换与发音控制体系（待验证 · active）

**说明本页关联的 Claim**

- 本页 `part-of` [[speech-technology-stack]]：[[speech-technology-stack-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[speech-technology-stack]] — `part-of` G2P 是 Speech Out 层的核心转换模块
- [[cascaded-pipeline]] — `part-of` G2P 是级联 TTS 管线的内部组件

## 来源日记

- [[2026-04-30-周四]] — Speech 调研完成，产出 Speech Out 深入文章
- [[Speech-Out深入：从G2P到SSML]] — 完整 G2P 工程解析

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 grapheme-to-phoneme `part-of` cascaded-pipeline；批准关系 grapheme-to-phoneme `part-of` speech-technology-stack｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 0012466d
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 grapheme-to-phoneme `contrasts` turn-taking｜—｜退役关系 [[grapheme-to-phoneme]] `contrasts` [[turn-taking]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6a945fae
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 grapheme-to-phoneme `uses` voice-live-agent｜—｜退役关系 [[grapheme-to-phoneme]] `uses` [[voice-live-agent]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e823af57
