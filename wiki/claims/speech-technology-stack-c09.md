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
- **关于关系**：[[voice-activity-detection]] `extends` [[turn-taking]]
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-23
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-23｜支持｜[[Voice-Live系列06：轮次控制的五道关卡]]
  - 官方文档｜2026-09-23｜支持｜[Voice Live API reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)｜schema 里检测器与策略开关分开
  - 官方文档｜2026-12-28｜支持｜[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)｜turn_detection 对象里检测器参数与 create_response / interrupt_response / auto_truncate 分列
- **复核**：2026-12-28 修订——依据：[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)

> `turn_detection` 是跨层混合对象：检测器参数（`threshold`/`prefix_padding_ms`/`silence_duration_ms`/`end_of_utterance_detection`）归 Speech 层，行为策略开关（`create_response`/`interrupt_response`/`auto_truncate`）归编排层——`server_vad` 在官方 schema 里同时列出 `create_response`、`interrupt_response`、`auto_truncate` 三个行为开关；其中 `interrupt_response` 在音频走 WebSocket PCM 的路径上实测为空转（见系列 06），所以实际可用的只有 `create_response`。这把本页"Semantic VAD 本质是 Turn-Taking Policy 的接口壳"（04-30）从分析推断升级为产品 schema 层面的显式分离证据。注意本页三层技术栈（Speech In / Core / Speech Out，功能流水线切分）与 VL06 三层归属（Speech 层/编排层/LLM 层，控制权切分）是不同切分轴，互为 extends 不冲突。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 50be997b
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→voice-activity-detection `extends` turn…｜不变｜补「关于关系」：这条 Claim 说明了 voice-activity-detection extends turn-taking｜校验 13b7ad11
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-09-25→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Voice Live API refer…；新增证据 官方文档/支持；引文改写｜状态 stale→active｜修订：schema 里检测器参数与行为开关分开仍然成立，且最新参考（2026-07-15）又新增了 smart end-of-turn 检测；但正文"server_vad 下行为开关只有 create_response 一个"与官方 schema 不符（schema 同时列了 create_response / interrupt_response / auto_truncate），作者实测"空转"另有说法。｜校验 f63dca2b
