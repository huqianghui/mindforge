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
- **关于关系**：[[end-of-turn-detection]] `extends` [[voice-activity-detection]]
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-27｜支持｜[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
  - 官方文档｜2026-04-27｜支持｜[developers.openai.com/api/docs/guides/realtime-vad](https://developers.openai.com/api/docs/guides/realtime-vad)
  - 官方文档｜2026-12-28｜支持｜[OpenAI Voice activity detection (VAD)](https://developers.openai.com/api/docs/guides/realtime-vad)｜semantic_vad 是判断用户说完的语义分类器；eagerness 调最大等待超时；interrupt_response 独立
- **复核**：2026-12-28 确认——依据：[OpenAI Voice activity detection (VAD)](https://developers.openai.com/api/docs/guides/realtime-vad)

> Semantic VAD 本质只判断"用户这一轮说话什么时候结束"，不决定"要不要打断 AI"。打断 = VAD 事件（speech_started）+ Interrupt Controller + 流式 TTS 控制。eagerness 参数只调 end-of-turn 阈值，不控制打断行为。
>
> 2026-09-25 范围限定（Voice Live 系列08）：本条对象是 **OpenAI `semantic_vad`**（模型内置、仅 gpt-realtime），成立；Azure `azure_semantic_vad` 是另一回事——官方定义为"噪音下更稳健的起止检测"，完整性判断（EOU）是另配的 `end_of_utterance_detection` 子对象，见对照 Claim 与 [[end-of-turn-detection]]。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6b6f29f9
- 2026-12-28 10:11｜人工（用户裁决，Claude Code 执行）｜关于关系 voice-activity-detection `produces` end…→end-of-turn-detection `extends` voice-a…｜不变｜冲突检测边层面问题裁决（2026-12-28）：VAD produces EOT 不合 produces 定义，删去；改挂 end-of-turn-detection extends voice-activity-detection｜校验 ef678622
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-09-25→2026-12-28；复核 （无）→2026-12-28 确认——依据：[OpenAI Voice activit…；新增证据 官方文档/支持｜状态 stale→active｜确认：OpenAI 官方指南仍把 semantic_vad 描述为判断用户说完的语义分类器，eagerness 调的是等待超时；interrupt_response 是 turn_detection 里另一个独立布尔字段。｜校验 236e82c3
