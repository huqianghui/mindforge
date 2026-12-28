---
title: "级联流水线（Cascaded Pipeline）"
created: "2026-04-17"
updated: "2026-12-23"
tags:
  - wiki
  - concept
  - architecture
  - voice-agent
  - speech
  - realtime
aliases:
  - "级联流水线"
  - "Cascaded Pipeline"
  - "级联管线"
  - "语音级联管线"
  - "Voice Cascaded Pipeline"
  - "语音级联管线架构"
  - "STT → LLM → TTS Pipeline"
related:
  - "[[harness-engineering]]"
  - "[[hybrid-linear-attention-architecture]]"
  - "[[realtime-protocol-selection]]"
  - "[[speech-technology-stack]]"
  - "[[turn-taking]]"
  - "[[voice-activity-detection]]"
  - "[[voice-live-agent]]"
---

# 级联流水线（Cascaded Pipeline）

## 摘要

级联流水线（Cascaded Pipeline）是实时语音 Agent 的经典架构模式：VAD → Turn Detection → STT → Agent/LLM → Response Planning → TTS → Audio Output。每个环节是独立可替换的模块，通过流式传输 + 流水线并行实现低延迟。

与端到端（End-to-End）架构相对，级联流水线在可控性、可调试性和模块可替换性上具有优势，但面临延迟累积和错误级联的挑战。论文论证其为"实时交互系统的本质结构"而非过渡方案。

企业级 Voice Agent 最常用的就是这种架构，在多语言、自定义声音、interim response 上仍占优（端到端已可用于生产但控制力较弱，2026-11-07 复核修订）。落到实现上是 STT → LLM → TTS 三个独立的流式组件，**低延迟的关键不是让单个组件更快，而是让它们重叠执行**——Salesforce 的级联管线做到约 755ms first-audio latency。

## 适用条件

- **前置依赖**：STT 服务（Azure Speech / Whisper）、LLM 服务（GPT-4 / Claude）、TTS 服务（Azure TTS / ElevenLabs）、WebSocket 基础设施
- **适用场景**：企业级实时语音对话系统（客服、助手、coaching）
- **不适用场景**：离线语音处理（无实时性要求）；纯研究环境（可用 E2E 模型实验）

## 步骤

### Step 1: Speech In（语音输入）

- **输入**：用户麦克风音频流
- **操作**：VAD 检测语音活动 → STT 流式转写为文本
- **输出**：用户语音的文本转写（partial + final transcript）
- **判断标准**：VAD 准确检测语音起止，STT 延迟 < 300ms

### Step 2: Core Processing（核心推理）

- **输入**：用户文本 + 对话历史 + 系统 prompt
- **操作**：LLM 流式生成回复，通过 sentence buffer 逐句输出
- **输出**：LLM 回复文本流（逐句）
- **判断标准**：首 token 延迟 < 500ms，sentence buffer 正确切分句子

### Step 3: Speech Out（语音输出）

- **输入**：LLM 回复文本（逐句）
- **操作**：TTS 逐句合成语音 → 流式播放
- **输出**：合成语音音频流
- **判断标准**：首句音频延迟（从用户停止说话到系统开始播放）< 1 秒

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 需要最低延迟 | Cascaded Pipeline + streaming overlap | Salesforce 验证 ~755ms first-audio |
| 需要全托管 | Azure Voice Live API | 牺牲控制换取低集成复杂度 |
| 研究/实验场景，或能接受较弱控制力 | E2E Native（如 Moshi） | 架构更简单；已可用于生产，但多语言、自定义声音、interim response 上控制力较弱 |
| 需要精细控制 VAD | Server-side VAD + 自定义阈值 | 默认 Semantic VAD 可能误判 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[cascaded-pipeline-c01]] 级联流水线是实时交互系统的本质结构（待验证 · active）
- [[cascaded-pipeline-c02]] 判断模块化的标准——能否单独替换（待验证 · active）
- [[voice-cascaded-pipeline-c01]] 低延迟关键在于组件重叠执行（待验证 · active）
- [[voice-cascaded-pipeline-c03]] Dialog Manager 是被 Voice Live 默认配置折叠掉的一层——应答门控把它重新展开为显式状态机（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[cascaded-vs-e2e-voice-c01]] 端到端已可用于企业生产但控制力较弱——级联与混合式在多语言、自定义声音、interim response 上仍占优（可用 · active）
- [[harness-engineering-c04]] 级联失败是 Harness Engineering 出现的核心驱动力（待验证 · active）
- [[voice-live-agent-c01]] 两种主流架构——级联管线与端到端（待验证 · active）

**说明本页关联的 Claim**

- 本页 `grounds` [[harness-engineering]]：[[harness-engineering-c04]]
- 本页 `implements` [[voice-live-agent]]：[[voice-live-agent-c01]]
- [[cascaded-vs-e2e-voice]] `produces` 本页：[[cascaded-vs-e2e-voice-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c03）
- 2026-04-06：论文论证级联流水线是企业场景的长期架构选择。
- 2026-04-11：补充模块化判断标准。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3
- 2026-12-23：同义词合并——原方法节点 Voice Cascaded Pipeline（voice-cascaded-pipeline）讲的是同一个架构，并入本节点：适用条件、步骤、决策点、别名、Claim 与关联一并迁入

## 关联概念

- [[voice-live-agent]] — `implements` Voice Live 挂级联类模型时就是级联流水线；也可挂 realtime 端到端或混合式
- [[speech-technology-stack]] — `implements` 把语音三层栈按独立模块流式串联起来的组织方式
- [[turn-taking]] — `uses` Turn Detection 是级联流水线的关键环节
- [[harness-engineering]] — `grounds` 级联失败驱动了 Harness Engineering 的出现
- [[realtime-protocol-selection]] — `constrains` 级联管线的延迟目标约束协议选择

## 来源日记

- [[2026-04-06-企业级实时语音Agent]] — Section 七 级联流水线完整架构
- [[Speech技术全景]] — Section 三 级联 vs 端到端两种架构路线
- [[Voice-Live系列01：Agent实现架构]] — 架构全景

## 修改记录

- 2026-12-23 14:43｜人工（用户裁决，Claude Code 执行）｜新增关系 cascaded-pipeline `uses` voice-activity-detection｜—｜同义词合并：voice-cascaded-pipeline 与本节点讲同一个语音级联管线架构，按用户裁决并入本节点，适用条件、步骤、决策点与关联一并迁入｜校验 cb2246c4
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 cascaded-pipeline `implements` speech-technology-stack；去掉关系 cascaded-pipeline `part-of` speech-technology-stack｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 56acb210
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[cascaded-pipeline]] `constrains` [[realtime-protocol-selection]]｜—｜批准关系 [[cascaded-pipeline]] `constrains` [[realtime-protocol-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 56acb210
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜去掉关系 cascaded-pipeline `contrasts` hybrid-linear-attention-architecture｜—｜退役关系 [[cascaded-pipeline]] `contrasts` [[hybrid-linear-attention-architecture]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6cba2238
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[cascaded-pipeline]] `uses` [[turn-taking]]｜—｜批准关系 [[cascaded-pipeline]] `uses` [[turn-taking]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6cba2238
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 cascaded-pipeline `uses` voice-activity-detection｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 097f4c9f
