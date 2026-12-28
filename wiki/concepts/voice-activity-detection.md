---
title: "Voice Activity Detection"
created: "2026-04-11"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - speech
  - voice
  - vad
aliases:
  - "VAD"
  - "语音活动检测"
related:
  - "[[cascaded-pipeline]]"
  - "[[speech-technology-stack]]"
  - "[[turn-taking]]"
  - "[[voice-live-agent]]"
  - "[[end-of-turn-detection]]"
---

# Voice Activity Detection

## 摘要

Voice Activity Detection（VAD）是实时语音交互中判断用户是否在说话的关键技术。现代实现分为两类：传统的 Server VAD（基于静音检测）和新一代 Semantic VAD（基于语义分类器）。深度学习 VAD 进一步分化为三条路径：Personal VAD（说话人条件化，13 万参数）、CNN+Attention VAD（时频双重注意力）、NAS-VAD（神经架构搜索，151K 参数，AUC 0.982）。Semantic VAD 本质只做 end-of-turn 检测，不等于打断能力——完整的 Voice Agent 打断需要 6 个组件协同。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[voice-activity-detection-c01]] OpenAI 提供两种 VAD 模式——Server VAD（静音检测）和 Semantic VAD（语义分类器）（可用 · active）
- [[voice-activity-detection-c02]] 基础能量 VAD 无法区分思考停顿和说完了（待验证 · active）
- [[voice-activity-detection-c03]] Silero VAD 实现轻量级高效 VAD（可用 · active）
- [[voice-activity-detection-c04]] 深度学习 VAD 分化为三条路径——Personal VAD / CNN+Attention / NAS-VAD（待验证 · active）
- [[voice-activity-detection-c05]] OpenAI semantic_vad 只做 end-of-turn 检测，不等于打断能力（范围限定：指 OpenAI 模型内置 semantic_vad）（可用 · active）
- [[voice-activity-detection-c06]] 完整 Voice Agent 打断需要 6 个必要组件协同（待验证 · active）
- [[voice-activity-detection-c07]] VAD 与关键词唤醒（KWS）是互补不可替代的两种技术（待验证 · active）
- [[voice-activity-detection-c08]] 同名"semantic VAD"两家语义不同——Azure azure_semantic_vad 管起止检测的噪音鲁棒性，EOU 另配；打断是编排层策略开关，与判停/开轮正交（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[end-of-turn-detection-c02]] azure_semantic_vad ≠ EOU——同名"semantic VAD"两家语义不同，起止检测与完整性判断是两个可选项（可用 · active）
- [[speech-technology-stack-c03]] VAD barge-in 支持对自然对话体验至关重要（可用 · active）
- [[speech-technology-stack-c06]] Semantic VAD 是 Azure 的独立能力，不是 GPT-4o 的内部能力；"Turn-Taking Policy 接口壳"的说法没有官方依据（可用 · active）
- [[speech-technology-stack-c09]] 检测器与策略开关的分离在 Voice Live schema 中显式化——"Semantic VAD 是 Turn-Taking Policy 接口壳"的生产级续证（可用 · active）
- [[turn-taking-c04]] 对话轮次延迟的首个生产实测分解——VAD 静音判定窗是每轮最大单项，话轮判停是决策参数而非技术延迟（已验证 · active）

**说明本页关联的 Claim**

- [[end-of-turn-detection]] `extends` 本页：[[end-of-turn-detection-c02]]、[[voice-activity-detection-c05]]、[[voice-activity-detection-c08]]
- 本页 `extends` [[turn-taking]]：[[speech-technology-stack-c09]]、[[turn-taking-c04]]
- 本页 `part-of` [[speech-technology-stack]]：[[speech-technology-stack-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 2 条：确认 1（c05）、修订 1（c08）
- 2026-04-30：VAD 论文深入分析后，摘要扩展为涵盖深度学习三条路径和 Semantic VAD ≠ 打断能力的关键区分。原有 Claims 仍有效，新 Claims 补充了更细粒度的技术路径和系统级打断机制。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、长效 4、待定 1
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 1

## 关联概念


- [[voice-live-agent]] — `part-of` Voice Live Agent 依赖 VAD 实现语音交互
- [[speech-technology-stack]] — `part-of` VAD 是 Speech 技术栈的基础组件
- [[turn-taking]] — `extends` Semantic VAD 本质是 Turn-Taking Policy 的接口，打断需要完整 Turn State Machine
- [[cascaded-pipeline]] — `part-of` VAD 是级联流水线的第一个模块（KWS → VAD → ASR → LLM → TTS）

## 来源日记

- [[2026-04-11-周六]] — Speech 相关技术调研中的 VAD 部分
- [[2026-04-12-周日]] — 追踪任务延续
- [[2026-04-27-周一]] — VAD 论文精读，深度学习 VAD 三条路径、Semantic VAD ≠ 打断、KWS vs VAD

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 voice-activity-detection `part-of` cascaded-pipeline；批准关系 voice-activity-detection `part-of` speech-technology-stack；批准关系 voice-activity-detection `part-of` voice-live-agent｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 954dee01
- 2026-12-28 10:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 voice-activity-detection `produces` end-of-turn-detection｜—｜冲突检测边层面问题裁决（2026-12-28）：produces 不合定义，删去；反方向 end-of-turn-detection extends 本节点已表达｜校验 77e04a5c
