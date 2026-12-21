---
title: "端到端已可用于企业生产但控制力较弱——级联与混合式在多语言、自定义声音、interim response 上仍占优"
id: cascaded-vs-e2e-voice-c01
tags:
  - wiki
  - claim
---

### Claim: 端到端已可用于企业生产但控制力较弱——级联与混合式在多语言、自定义声音、interim response 上仍占优
- **ID**：cascaded-vs-e2e-voice-c01
- **关于**：[[cascaded-vs-e2e-voice]]
- **来源**：[[2026-04-06-企业级实时语音Agent]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：Microsoft Learn Build a voice agent with hosted agents 把 speech-to-speech（GPT-4o Realtime、gpt-realtime）与级联并列为官方支持的路径 https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent ；Migrate from Voice Live 文档 https://learn.microsoft.com/en-us/azure/foundry/agen

> **现行结论（2026-11-07 降级）**：“唯一生产可行架构仍是级联”过强：Foundry voice agent 已把 gpt-realtime 类 speech-to-speech 作为一等选项，只是 interim response 等能力仅级联支持。
>
> 以下为原记录：
> 2026 年企业级唯一生产可行架构仍是 STT → LLM → TTS 级联管线。Level 1 Fully E2E（如 Moshi）有研究价值无工程价值。
