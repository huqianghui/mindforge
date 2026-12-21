---
title: "OpenAI 提供两种 VAD 模式——Server VAD（静音检测）和 Semantic VAD（语义分类器）"
id: voice-activity-detection-c01
tags:
  - wiki
  - claim
---

### Claim: OpenAI 提供两种 VAD 模式——Server VAD（静音检测）和 Semantic VAD（语义分类器）
- **ID**：voice-activity-detection-c01
- **关于**：[[voice-activity-detection]]
- **来源**：[[2026-04-11-周六]]、[[2026-04-12-周日]]
- **首次出现**：2026-04-11
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：OpenAI VAD 文档 https://developers.openai.com/api/docs/guides/realtime-vad ：server_vad 与 semantic_vad 两种；eagerness 取 low/medium/high/auto；Azure 对应 azure_semantic_vad 见 https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to

> OpenAI Realtime API 提供两种 VAD 模式：Server VAD 基于静音检测，可调参数包括 threshold、prefix_padding、silence_duration；Semantic VAD 使用语义分类器，通过 eagerness 参数控制打断灵敏度。参考：OpenAI Realtime VAD Guide。Azure 也有对应的 Semantic VAD vs Basic Server VAD。
