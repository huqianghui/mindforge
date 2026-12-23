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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/foundry/agents/how](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent)
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/foundry/agen](https://learn.microsoft.com/en-us/azure/foundry/agen)
  - 推断｜2026-04-13｜支持｜[[2026-04-06-企业级实时语音Agent]]
- **复核**：2026-11-07 降级——依据：依据：Microsoft Learn Build a voice agent with hosted agents 把 speech-to-speech（GPT-4o Realtime、gpt-realtime）与级联并列为官方支持的路径 https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent ；Migrate from Voice Live 文档 https://learn.microsoft.com/en-us/azure/foundry/agen

> **现行结论（2026-11-07 降级）**：“唯一生产可行架构仍是级联”过强：Foundry voice agent 已把 gpt-realtime 类 speech-to-speech 作为一等选项，只是 interim response 等能力仅级联支持。
>
> 以下为原记录：
> 2026 年企业级唯一生产可行架构仍是 STT → LLM → TTS 级联管线。Level 1 Fully E2E（如 Moshi）有研究价值无工程价值。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7394ee8f
