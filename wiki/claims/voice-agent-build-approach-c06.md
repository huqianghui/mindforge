---
title: "Hosted Agent 做语音有明确上限——帧 1 MB、单连接约 30 分钟、沙箱 2 vCPU / 4 GiB，要按重连协议设计"
id: voice-agent-build-approach-c06
tags:
  - wiki
  - claim
---

### Claim: Hosted Agent 做语音有明确上限——帧 1 MB、单连接约 30 分钟、沙箱 2 vCPU / 4 GiB，要按重连协议设计
- **ID**：voice-agent-build-approach-c06
- **关于**：[[voice-agent-build-approach]]
- **来源**：[[foundry-agent-type-selection]]
- **首次出现**：2026-11-07
- **最近更新**：2026-11-08
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：[Build a voice agent with hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent)

> WebSocket 帧上限 1 MB（超限关闭码 1009）；平台滚动回收基础设施，单连接约 30 分钟发关闭码 1001，客户端用同一 `agent_session_id` 重连，平台不重放丢失的帧，应用层续传要容器自己做；沙箱最高 2 vCPU / 4 GiB，语音建议至少 1 vCPU / 2 GiB。session 闲置超时默认 15 分钟、可配置（两篇官方文档给的上限不一致：2~60 分钟与 2~240 分钟）。
