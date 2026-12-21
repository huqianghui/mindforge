---
title: "Intelligent Dictation"
created: "2026-05-24"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - voice
  - speech-to-text
  - productivity
  - paradigm-shift
aliases:
  - "智能听写"
  - "Speech Writing"
related: []
---

# Intelligent Dictation

## 摘要

Intelligent Dictation（智能听写）是语音输入领域的第三代范式，核心转变是从"Speech Recognition"（记录你说了什么）到"Speech Writing"（写出你想表达什么）。代表产品包括 Typeless、Wispr Flow、Aqua Voice。与传统 STT 相比，智能听写在 ASR（L1）之上增加了 L2-L6 五层价值——去噪、语义重组、格式化、场景适配、个性化，通过 LLM 后处理层将语音识别的原始输出转化为 ready-to-use 文本。

## Claims

### Claim: 语音输入存在六层价值模型（L1-L6）
- **ID**：intelligent-dictation-c01
- **来源**：[[Typeless深度解析]]
- **首次出现**：2026-05-20
- **最近更新**：2026-05-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：语音输入 六层价值模型 Typeless

> L1 语音识别（WER 优化）→ L2 文本清洗（去除 um/uh/重复）→ L3 语义重组（理解意图重组语序）→ L4 格式化（自动识别列表/步骤/要点）→ L5 场景适配（根据 App 切换语气）→ L6 个性化（学习用户表达风格）。传统 STT 只覆盖 L1，Typeless 等产品专攻 L2-L6。

### Claim: 语音输入经历三代范式演进
- **ID**：intelligent-dictation-c02
- **来源**：[[Typeless深度解析]]
- **首次出现**：2026-05-20
- **最近更新**：2026-05-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：三代范式 Intelligent Dictation

> 第一代 Accurate Transcription（Azure Speech、Google STT）→ 第二代 Smart Transcription（Whisper、AssemblyAI）→ 第三代 Intelligent Dictation（Typeless、Wispr Flow）。本质变化：从"忠实记录"到"写出想表达什么"，加入 LLM 后处理层理解语义意图后重新组织输出。

### Claim: 底层 ASR 已"够用"，差异化在 L2-L6 上层
- **ID**：intelligent-dictation-c03
- **来源**：[[Typeless深度解析]]
- **首次出现**：2026-05-20
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：依据：第三方基准 https://superwhisper.com/benchmarks/wispr-flow-raw 显示不同数据集 WER 3.5%~8.7%；https://voicedash.ai/wispr-flow-vs-typeless 显示 Wispr 3.9% 而 Typeless 因重写约 20%；MLCommons 引述 Whisper 干净语音词准确率 97.93%（线索级）

> **现行结论（2026-11-07 修订）**：去掉“Whisper WER 7.6%”这种单一数字，改为 WER 随数据集在约 2%~9% 浮动，“底层够用”的判断保留
>
> 以下为原记录：
> Whisper 的 WER 已达 7.6%，差异化不在底层引擎而在上层产品能力。Typeless 不跟 Azure/Google 竞争 L1，而是站在 L1 之上专攻"最后一公里"。产品洞察：用户要的不是"准确的转录"，而是"不用打字就能产出好文本"。

### Claim: App-aware tone switching 是智能听写的关键创新
- **ID**：intelligent-dictation-c04
- **来源**：[[Typeless深度解析]]
- **首次出现**：2026-05-20
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：Typeless 官方博客称按所用 App 调整语气 https://www.typeless.com/blog/typeless-vs-wispr-flow

> 根据目标应用（Slack vs Gmail vs Notion）自动调整输出语气，本质是 context injection 策略。结合 Whisper Mode（低声输入）和 Edit via voice（语音修改已有文本），形成完整的语音交互闭环。

## 冲突与演进

- **2026-08-16**：全部 4 条 Claims 证据停在 2026-05-24，距今 84 天超过 60 天线，维护标 stale，等新证据复核。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2、确认 1

## 关联概念


## 来源日记

- [[2026-05-20-周三]] — 调查 Typeless，整理深度解析文章
