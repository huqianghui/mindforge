---
title: "Voice Live 挂 Agent 是会话级绑定 + 服务端编排，不是 function call"
id: voice-live-agent-c10
tags:
  - wiki
  - claim
---

### Claim: Voice Live 挂 Agent 是会话级绑定 + 服务端编排，不是 function call
- **ID**：voice-live-agent-c10
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to ：Agent 模式用 agent_id + project_id 查询参数；自定义 agent 时 instructions 不支持；interim_response 的 latency/tool 触发器见 https://learn.microsoft.com/en-us/azure/ai-services/speech-service/…

> 绑定通过 WebSocket 连接 URL 的 query 参数（`agent_id` + `project_id`）在会话建立时完成，而非运行时把 Agent 当工具调用。证据：挂 Agent 后 session 的 `instructions` 字段被禁用（推理归 Agent），且服务端会推送 `interim_response`（TOOL/LATENCY 类型）填补 Agent 推理延迟——这是服务端编排器行为，function call 模式不会有。
