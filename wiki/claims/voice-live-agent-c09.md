---
title: "Voice Live 独立成服务，Agent 是可选挂载的大脑之一"
id: voice-live-agent-c09
tags:
  - wiki
  - claim
---

### Claim: Voice Live 独立成服务，Agent 是可选挂载的大脑之一
- **ID**：voice-live-agent-c09
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-19｜支持｜[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
  - 官方文档｜2026-07-19｜支持｜[learn.microsoft.com/en-us/azure/ai-services/speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜Voice Live 文档：agent 为可选挂载
- **复核**：2026-11-07 修订——依据：依据：Azure/VoiceLive/Voice-Live系列02：解耦Agent-Service后的架构演进.md 第 28 行更新（2026-09-19）：Agent 选不到 gpt-realtime 是 bug 且已修复，非解耦设计

> **修订说明（2026-11-07 修订）**：“模型归属反转”的因果删掉；保留“Voice Live 独立成服务、Agent 为可选挂载、三种合作模式”，并注明 Agent 可搭 gpt-realtime
>
> 以下为原记录：
> Voice Live API 从 Agent Service 解耦为独立服务后，Realtime 模型归 Voice Live 持有，Agent 变成可选挂载项。三种合作模式：模式一（传统 Agent，语音自理）、模式二（Voice Live 独立会话，不挂 Agent）、模式三（Voice Live 挂 Agent，语音层与推理层分工）。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b35f3c5f
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 79579371
