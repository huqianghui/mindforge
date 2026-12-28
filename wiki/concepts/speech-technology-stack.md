---
title: "Speech Technology Stack"
created: "2026-04-13"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - speech
  - asr
  - tts
  - turn-taking
aliases:
  - "语音技术栈"
related:
  - "[[intelligent-dictation]]"
  - "[[realtime-protocol-selection]]"
  - "[[voice-live-agent]]"
  - "[[viseme]]"
  - "[[end-of-turn-detection]]"
---

# Speech Technology Stack

## 摘要

实时语音 Agent 涉及三层技术栈：Speech In（VAD、降噪、回声消除、AGC）、Core Processing（ASR、LLM 推理、Turn-Taking）、Speech Out（TTS、流式合成）。Turn-Taking 是最深层的技术挑战——基础能量 VAD 无法区分"思考停顿"和"说完了"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[speech-technology-stack-c01]] 实时语音 Agent 涉及三层技术栈（待验证 · active）
- [[speech-technology-stack-c03]] VAD barge-in 支持对自然对话体验至关重要（可用 · active）
- [[speech-technology-stack-c04]] Speech Out 层核心是 G2P 转换与发音控制体系（待验证 · active）
- [[speech-technology-stack-c05]] 音频前处理链有严格执行顺序（待验证 · active）
- [[speech-technology-stack-c06]] Semantic VAD 是 Azure 的独立能力，不是 GPT-4o 的内部能力；"Turn-Taking Policy 接口壳"的说法没有官方依据（可用 · active）
- [[speech-technology-stack-c07]] 语音输入产品经历三代范式演进——从准确转录到智能听写（待验证 · active）
- [[speech-technology-stack-c08]] 音量包络驱动是"简化口型同步"与"精细口型同步"的分界——只认音量不认发音（已验证 · active）
- [[speech-technology-stack-c09]] 检测器与策略开关的分离在 Voice Live schema 中显式化——"Semantic VAD 是 Turn-Taking Policy 接口壳"的生产级续证（可用 · active）
- [[speech-technology-stack-c10]] AEC 的参考信号从哪来是数字人场景的隐藏维度——服务端默认参考失配，需 Live-Reference AEC（可用 · active）
- [[speech-technology-stack-c11]] 采样率与编解码按方向分——上行为机器听（识别器原生 16 kHz，8 kHz 以内信息足够），下行为人听（TTS 24 kHz 保 8~12 kHz 亮度）；Voice Live 输入默认 24 kHz 是协议继承，级联配置降 16 kHz 省三分之一上行且转写无差异；WS 上行只收 pcm16 / G.711 无 Opus，Opus 48 kHz 只是时钟标签（已验证 · active）
- [[speech-technology-stack-c12]] Speech Out 层的"声"与 LLM 层的"字"是两套控制面——语速、表现力 / 情绪、发音走 `session.voice` 会话级参数而非逐句 SSML；旋钮不等于生效要靠回显断言；`voice.type` 与模型是硬约束，配错静默失败（已验证 · active）
- [[speech-technology-stack-c13]] Opus 是编码格式而非 WebRTC 专属，"只有 WebRTC 能用 Opus"是 Voice Live WS 接口限制——WS 输入只收 pcm16 / G.711；只想省带宽可只在浏览器到后端一段用 Opus，想消除卡顿则必须换 WebRTC（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[voice-activity-detection-c02]] 基础能量 VAD 无法区分思考停顿和说完了（待验证 · active）

**说明本页关联的 Claim**

- [[grapheme-to-phoneme]] `part-of` 本页：[[speech-technology-stack-c04]]
- 本页 `produces` [[intelligent-dictation]]：[[speech-technology-stack-c07]]
- [[voice-activity-detection]] `part-of` 本页：[[speech-technology-stack-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 4 条：修订 4（c09 c10 c11 c12）
- 2026-09-12：注入音量包络口型同步 Claim（Blender 系列04 实测）——Speech Out 层新增"音频信号直接驱动动画"的实现档与简化/精细分界判据，页面 active 证据回填。
- 2026-10-02：注入 Voice Live 系列01 4.5.1 + 系列12 §四（采样率与编解码按方向分：上行为机器、下行为人；24 kHz 协议继承、16 kHz 实测无损、WS 不收 Opus、Opus 48k 时钟标签）与系列09（`session.voice` 会话级参数 vs 逐句 SSML、旋钮不等于生效、`voice.type` 硬约束）两条 Claim——Speech In 的采样率层与 Speech Out 的发音控制体系（G2P / Lexicon）04 月 Claims 获生产级续证。
- 2026-10-11：注入 Voice Live 系列16 §七 Opus Claim——澄清"Opus 只有 WebRTC 能用"是 Voice Live WS 接口限制而非编码与传输绑定，补"省带宽首段 Opus / 消卡顿必须 WebRTC"方向判据。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4、待定 1
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 1
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（音量包络是简化与精细口型的分界，Azure 55 项 60 FPS 面部系数仍成立）

## 关联概念


- [[voice-live-agent]] — `part-of` 语音技术栈服务于 Voice Live Agent
- [[intelligent-dictation]] — `produces` 语音技术栈 L1 之上的产品层演进
- [[realtime-protocol-selection]] — `uses` 语音技术栈的传输层依赖协议选型

## 来源日记

- [[Speech技术全景]] — 技术全景
- [[Voice-Live系列01：Agent实现架构]] — VAD barge-in
- [[Speech-Out深入：从G2P到SSML]] — Speech Out 层 G2P 深入分析
- [[Typeless深度解析]] — 语音输入三代演进与智能听写
- [[Blender系列04：人物面试动画实战]] — 音量包络口型同步实现与简化/精细分界
- [[Voice-Live系列01：Agent实现架构]] — 4.5.1 输入采样率 24 kHz vs 16 kHz（协议继承 / 语音工程 / 四种上行格式代价表，2026-09-30 增补）
- [[Voice-Live系列12：数字人弱网表现]] — §四 Opus 与 PCM、48 kHz 时钟标签、上行为机器下行为人、立体声 130 kbps
- [[Voice-Live系列09：脚本朗读的机制化]] — 第六节 `session.voice` 参数表与两个限制、旋钮未接入陷阱、`voice.type` 允许清单
- [[Voice-Live系列16：传输层概念对齐]] — §七 Opus 三种模式、与 PCM16 带宽差、WS 接口格式限制与第一段 Opus 方案

## 修改记录

- 2026-12-23 14:28｜人工（用户裁决，Claude Code 执行）｜去掉关系 speech-technology-stack `part-of` end-of-turn-detection｜—｜删除方向写反的 part-of：本意是判停属于技术栈，判停已经由 turn-taking 归入技术栈；这条边使 part-of 成环（speech-technology-stack → end-of-turn-detection → turn-taking → speech-technology-stack）｜校验 2dca7372
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 speech-technology-stack `part-of` voice-live-agent｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 2dca7372
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[speech-technology-stack]] `produces` [[viseme]]｜—｜批准关系 [[speech-technology-stack]] `produces` [[viseme]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 2dca7372
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[speech-technology-stack]] `uses` [[realtime-protocol-selection]]｜—｜批准关系 [[speech-technology-stack]] `uses` [[realtime-protocol-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 2dca7372
- 2026-12-28 10:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 speech-technology-stack `produces` viseme｜—｜冲突检测边层面问题裁决（2026-12-28）：produces 不合定义，删去；反方向 viseme part-of 本节点已表达｜校验 948cdc5b
