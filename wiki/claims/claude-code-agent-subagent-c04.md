---
title: "Teammate 是具有名字、收件箱和独立 Agent Loop 的长期协作者"
id: claude-code-agent-subagent-c04
tags:
  - wiki
  - claim
---

### Claim: Teammate 是具有名字、收件箱和独立 Agent Loop 的长期协作者
- **ID**：claude-code-agent-subagent-c04
- **关于**：[[claude-code-agent-subagent]]、[[agent-loop-architecture]]
- **关于关系**：[[claude-code-agent-subagent]] `uses` [[agent-loop-architecture]]
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Agent teams https://code.claude.com/docs/en/agent-teams

> **现行结论（2026-11-07 修订）**：Claude Code 官方已有 Agent teams：队友有独立 context、可直接互发消息、共享任务列表，由 lead 协调；官方机制并非原文的 JSONL inbox / .team/config.json（那是 learn-claude-code 教学实现）。正文标明「教学实现」与「官方 Agent teams」两个层次
>
> 以下为原记录：
> Teammate 与 Subagent 的本质区别：Subagent 是一次性委派（fire-and-forget），执行完即销毁；Teammate 有持久身份（name）、独立收件箱（JSONL inbox）和长期运行的 Agent Loop，通过 TeamConfig（`.team/config.json`）注册，通过 MessageEnvelope（type/from/content/timestamp）通信。
