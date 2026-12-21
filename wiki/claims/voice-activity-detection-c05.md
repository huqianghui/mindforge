---
title: "OpenAI semantic_vad 只做 end-of-turn 检测，不等于打断能力（范围限定：指 OpenAI 模型内置 semantic_vad）"
id: voice-activity-detection-c05
tags:
  - wiki
  - claim
---

### Claim: OpenAI semantic_vad 只做 end-of-turn 检测，不等于打断能力（范围限定：指 OpenAI 模型内置 semantic_vad）
- **ID**：voice-activity-detection-c05
- **关于**：[[voice-activity-detection]]、[[end-of-turn-detection]]
- **关于关系**：[[voice-activity-detection]] `produces` [[end-of-turn-detection]]
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> Semantic VAD 本质只判断"用户这一轮说话什么时候结束"，不决定"要不要打断 AI"。打断 = VAD 事件（speech_started）+ Interrupt Controller + 流式 TTS 控制。eagerness 参数只调 end-of-turn 阈值，不控制打断行为。
>
> 2026-09-25 范围限定（Voice Live 系列08）：本条对象是 **OpenAI `semantic_vad`**（模型内置、仅 gpt-realtime），成立；Azure `azure_semantic_vad` 是另一回事——官方定义为"噪音下更稳健的起止检测"，完整性判断（EOU）是另配的 `end_of_utterance_detection` 子对象，见对照 Claim 与 [[end-of-turn-detection]]。
