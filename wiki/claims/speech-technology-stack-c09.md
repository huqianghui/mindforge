---
title: "检测器与策略开关的分离在 Voice Live schema 中显式化——\"Semantic VAD 是 Turn-Taking Policy 接口壳\"的生产级续证"
id: speech-technology-stack-c09
tags:
  - wiki
  - claim
---

### Claim: 检测器与策略开关的分离在 Voice Live schema 中显式化——"Semantic VAD 是 Turn-Taking Policy 接口壳"的生产级续证
- **ID**：speech-technology-stack-c09
- **关于**：[[speech-technology-stack]]、[[turn-taking]]、[[voice-activity-detection]]
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-23
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> `turn_detection` 是跨层混合对象：检测器参数（`threshold`/`prefix_padding_ms`/`silence_duration_ms`/`end_of_utterance_detection`）归 Speech 层，行为策略开关（`create_response`/`interrupt_response`/`auto_truncate`）归编排层——`server_vad` 下行为开关确实只有 `create_response` 一个。这把本页"Semantic VAD 本质是 Turn-Taking Policy 的接口壳"（04-30）从分析推断升级为产品 schema 层面的显式分离证据。注意本页三层技术栈（Speech In / Core / Speech Out，功能流水线切分）与 VL06 三层归属（Speech 层/编排层/LLM 层，控制权切分）是不同切分轴，互为 extends 不冲突。
