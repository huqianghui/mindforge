---
title: "级联流水线（Cascaded Pipeline）"
created: "2026-04-17"
updated: "2026-11-07"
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
related:
  - "[[harness-engineering]]"
  - "[[hybrid-linear-attention-architecture]]"
  - "[[realtime-protocol-selection]]"
  - "[[speech-technology-stack]]"
  - "[[turn-taking]]"
  - "[[voice-live-agent]]"
---

# 级联流水线（Cascaded Pipeline）

## 摘要

级联流水线（Cascaded Pipeline）是实时语音 Agent 的经典架构模式：VAD → Turn Detection → STT → Agent/LLM → Response Planning → TTS → Audio Output。每个环节是独立可替换的模块，通过流式传输 + 流水线并行实现低延迟。

与端到端（End-to-End）架构相对，级联流水线在可控性、可调试性和模块可替换性上具有优势，但面临延迟累积和错误级联的挑战。论文论证其为"实时交互系统的本质结构"而非过渡方案。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[cascaded-pipeline-c01]] 级联流水线是实时交互系统的本质结构（0.5 · active）
- [[cascaded-pipeline-c02]] 判断模块化的标准——能否单独替换（0.5 · active）

**也关于本页的 Claim**（主页面在别处）

- [[harness-engineering-c04]] 级联失败是 Harness Engineering 出现的核心驱动力（0.5 · active）
- [[voice-live-agent-c01]] 两种主流架构——级联管线与端到端（0.5 · active）

**说明本页关联的 Claim**

- 本页 `grounds` [[harness-engineering]]：[[harness-engineering-c04]]
- 本页 `implements` [[voice-live-agent]]：[[voice-live-agent-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-06：论文论证级联流水线是企业场景的长期架构选择。
- 2026-04-11：补充模块化判断标准。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[voice-live-agent]] — `implements` Voice Live Agent 基于级联流水线构建
- [[speech-technology-stack]] — `part-of` 级联流水线是 Speech 三层栈的组织形式
- [[turn-taking]] — `uses` Turn Detection 是级联流水线的关键环节
- [[harness-engineering]] — `grounds` 级联失败驱动了 Harness Engineering 的出现
- [[realtime-protocol-selection]] — `constrains` 级联管线的延迟目标约束协议选择
- [[hybrid-linear-attention-architecture]] — `contrasts` 推理架构选型与级联/端到端管线选型同属"为约束选架构"的工程决策族

## 来源日记

- [[2026-04-06-企业级实时语音Agent]] — Section 七 级联流水线完整架构
- [[Speech技术全景]] — Section 三 级联 vs 端到端两种架构路线
