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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Build a voice agent with hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent)
  - 推断｜2026-11-07｜支持｜[[foundry-agent-type-selection]]
- **复核**：2026-11-07 修订——依据：[Build a voice agent with hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent)

> WebSocket 帧上限 1 MB（超限关闭码 1009）；平台滚动回收基础设施，单连接约 30 分钟发关闭码 1001，客户端用同一 `agent_session_id` 重连，平台不重放丢失的帧，应用层续传要容器自己做；沙箱最高 2 vCPU / 4 GiB，语音建议至少 1 vCPU / 2 GiB。session 闲置超时默认 15 分钟、可配置（两篇官方文档给的上限不一致：2~60 分钟与 2~240 分钟）。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 05e32322
