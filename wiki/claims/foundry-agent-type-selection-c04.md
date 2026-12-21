---
title: "Hosted Agent 有一组不可忽视的硬约束"
id: foundry-agent-type-selection-c04
tags:
  - wiki
  - claim
---

### Claim: Hosted Agent 有一组不可忽视的硬约束
- **ID**：foundry-agent-type-selection-c04
- **关于**：[[foundry-agent-type-selection]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：依据：Microsoft Learn Build a voice agent with hosted agents，Limits 表 https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent （extract 原文）

> **现行结论（2026-11-07 修订）**：WebSocket 帧上限 1 MB（超限关闭码 1009）、单连接约 30 分钟（平台滚动回收时发关闭码 1001，用同一 agent_session_id 重连，平台不重放丢失的帧）、沙箱最高 2 vCPU / 4 GiB（语音建议至少 1 vCPU / 2 GiB）。session 闲置超时默认 15 分钟、可配置，但两篇官方文档口径不一致：Hosted agents 概念页写 2~60 分钟，语音 agent 页写 2~240 分钟（最长 4 小时），以实测为准。Hosted 现在有官方的语音 agent 与 Telephony integration 章节，原来的“无 PSTN、电话场景直接撞墙”已过时，改为“有明确上限，按重连协议设计”；“无 WebRTC”本轮未找到原文，待核
>
> 以下为原记录：
> WebSocket 帧上限 1MB、单连接上限 30min、idle 15min 断连、容器 2vCPU、无 WebRTC、无 PSTN。语音重、长会话、电话场景在 Hosted 上会直接撞墙，选型时必须先过这张硬约束表。
