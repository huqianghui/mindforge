---
title: "同名\"semantic VAD\"两家语义不同——Azure azure_semantic_vad 管起止检测的噪音鲁棒性，EOU 另配；打断是编排层策略开关，与判停/开轮正交"
id: voice-activity-detection-c08
tags:
  - wiki
  - claim
---

### Claim: 同名"semantic VAD"两家语义不同——Azure azure_semantic_vad 管起止检测的噪音鲁棒性，EOU 另配；打断是编排层策略开关，与判停/开轮正交
- **ID**：voice-activity-detection-c08
- **关于**：[[voice-activity-detection]]、[[end-of-turn-detection]]
- **关于关系**：[[end-of-turn-detection]] `extends` [[voice-activity-detection]]
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]、[[Voice-Live系列07：重复致谢排查]]、[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-23
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-23｜支持｜[[Voice-Live系列06：轮次控制的五道关卡]]
  - 推断｜2026-09-23｜支持｜[[Voice-Live系列07：重复致谢排查]]
  - 推断｜2026-09-23｜支持｜[[Voice-Live系列08：应答门控]]
  - 官方文档｜2026-09-23｜支持｜[developers.openai.com/api/docs/guides/realtime-vad](https://developers.openai.com/api/docs/guides/realtime-vad)
  - 官方文档｜2026-09-23｜支持｜[learn.microsoft.com/en-us/azure/ai-services/speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)
  - 官方文档｜2026-12-28｜支持｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜azure_semantic_vad 适用所有模型；create_response / interrupt_response 为独立字段
  - 官方文档｜2026-12-28｜限定｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜interrupt_response 仅 azure_semantic_vad 类型可用（server_vad 与 semantic_vad 下不可用）
- **复核**：2026-12-28 修订——依据：[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)

> Voice Live 实际有三种 VAD 归属两层：OpenAI `semantic_vad`（模型内置、仅 gpt-realtime、`eagerness`）与 Azure `azure_semantic_vad(_multilingual)`（Azure Speech 层、全模型可用）名似层异；只开 `azure_semantic_vad` 不配 EOU 块，停顿仍按 `silence_duration_ms` 一刀切。打断与开轮相互独立：`interrupt_response` 与 `create_response` 是两个正交的编排层开关（Voice Live 文档注明 `interrupt_response` 只在 `azure_semantic_vad` 与 `azure_semantic_vad_multilingual` 类型下可用）——不需要为"应用全权控制开轮"关掉整个 VAD。反向实例（VL07 生产复现）：`interrupt_response=true` 下任何被判为语音的声音（含数字人回声）都会打断播报并开新一段用户发言、再触发一次开轮——"完整打断需 6 组件协同"的反向印证：打断链路每一环都可能被噪音/回声劫持，数字人场景需 Live-Reference AEC 治源头。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持、官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4af52e49
- 2026-12-28 10:11｜人工（用户裁决，Claude Code 执行）｜关于关系 voice-activity-detection `produces` end…→end-of-turn-detection `extends` voice-a…｜不变｜冲突检测边层面问题裁决（2026-12-28）：VAD produces EOT 不合 produces 定义，删去；改挂 end-of-turn-detection extends voice-activity-detection｜校验 d37da9af
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-09-25→2026-12-28；复核 （无）→2026-12-28 修订——依据：[How to use the Voice…；新增证据 官方文档/支持、官方文档/限定；引文改写｜状态 stale→active｜修订：两家 semantic VAD 差异与 EOU 另配、create_response / interrupt_response 为独立布尔都核到；但 Voice Live 文档明确 interrupt_response "Only available with type azure_semantic_vad and azure_semantic_vad_multilingual"，正文"不需要关掉整个 VAD"成立，但需补这个限定；"6 组件协同"与回声劫持是库内实测推断，非官方内容，未核。｜校验 3f617fc3
