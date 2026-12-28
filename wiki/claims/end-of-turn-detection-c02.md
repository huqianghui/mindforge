---
title: "azure_semantic_vad ≠ EOU——同名\"semantic VAD\"两家语义不同，起止检测与完整性判断是两个可选项"
id: end-of-turn-detection-c02
tags:
  - wiki
  - claim
---

### Claim: azure_semantic_vad ≠ EOU——同名"semantic VAD"两家语义不同，起止检测与完整性判断是两个可选项
- **ID**：end-of-turn-detection-c02
- **关于**：[[end-of-turn-detection]]、[[voice-activity-detection]]
- **关于关系**：[[end-of-turn-detection]] `extends` [[voice-activity-detection]]
- **来源**：[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列08：应答门控]]

> Azure `azure_semantic_vad` 的官方定义是"用语义语音模型判断用户开始与停止说话，在噪音环境下更稳健"——解决的是**起止检测的噪音鲁棒性**；"这句话完整了没"是另配的子对象 `end_of_utterance_detection`。只开 `azure_semantic_vad` 不配 EOU 块，停顿仍按 `silence_duration_ms` 一刀切。对照 OpenAI `semantic_vad`（模型内置、仅 gpt-realtime、`eagerness` 参数）——名似层异。另：API 默认不开 EOU 而官方 Agent quickstart 开着（`azure_semantic_vad` + `semantic_detection_v1_multilingual`）——"推荐配置≠默认值"；默认不开的三条推断理由（与 Realtime API 默认一致/语言覆盖有限/短指令场景 timeout 不利）系文章自标推断（置信度 0.6）。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d3790d96
- 2026-12-28 10:11｜人工（用户裁决，Claude Code 执行）｜关于关系 end-of-turn-detection `extends` voice-a…→end-of-turn-detection `extends` voice-a…｜不变｜冲突检测边层面问题裁决（2026-12-28）：VAD produces EOT 删去，只留 extends｜校验 b6b499ea
