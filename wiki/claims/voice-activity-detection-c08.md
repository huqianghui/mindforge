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
- **关于关系**：[[voice-activity-detection]] `produces` [[end-of-turn-detection]]
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]、[[Voice-Live系列07：重复致谢排查]]、[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-23
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> Voice Live 实际有三种 VAD 归属两层：OpenAI `semantic_vad`（模型内置、仅 gpt-realtime、`eagerness`）与 Azure `azure_semantic_vad(_multilingual)`（Azure Speech 层、全模型可用）名似层异；只开 `azure_semantic_vad` 不配 EOU 块，停顿仍按 `silence_duration_ms` 一刀切。打断与开轮相互独立：`interrupt_response` 与 `create_response` 是两个正交的编排层开关——不需要为"应用全权控制开轮"关掉整个 VAD。反向实例（VL07 生产复现）：`interrupt_response=true` 下任何被判为语音的声音（含数字人回声）都会打断播报并开新一段用户发言、再触发一次开轮——"完整打断需 6 组件协同"的反向印证：打断链路每一环都可能被噪音/回声劫持，数字人场景需 Live-Reference AEC 治源头。
