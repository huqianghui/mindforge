---
title: "Teammate 对应官方的 Agent teams：队友有独立上下文、可以互发消息、共享任务列表，由 lead 协调；名字加 JSONL 收件箱的做法是教学实现"
id: claude-code-agent-subagent-c04
tags:
  - wiki
  - claim
---

### Claim: Teammate 对应官方的 Agent teams：队友有独立上下文、可以互发消息、共享任务列表，由 lead 协调；名字加 JSONL 收件箱的做法是教学实现
- **ID**：claude-code-agent-subagent-c04
- **关于**：[[claude-code-agent-subagent]]、[[agent-loop-architecture]]
- **关于关系**：[[claude-code-agent-subagent]] `uses` [[agent-loop-architecture]]
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/agent-teams](https://code.claude.com/docs/en/agent-teams)
  - 推断｜2026-04-16｜支持｜[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Agent teams https://code.claude.com/docs/en/agent-teams

> **原论断**：Teammate 是具有名字、收件箱和独立 Agent Loop 的长期协作者
>
> **修订说明（2026-11-07 修订）**：Claude Code 官方已有 Agent teams：队友有独立 context、可直接互发消息、共享任务列表，由 lead 协调；官方机制并非原文的 JSONL inbox / .team/config.json（那是 learn-claude-code 教学实现）。正文标明「教学实现」与「官方 Agent teams」两个层次
>
> 以下为原记录：
> Teammate 与 Subagent 的本质区别：Subagent 是一次性委派（fire-and-forget），执行完即销毁；Teammate 有持久身份（name）、独立收件箱（JSONL inbox）和长期运行的 Agent Loop，通过 TeamConfig（`.team/config.json`）注册，通过 MessageEnvelope（type/from/content/timestamp）通信。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 43fa7144
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Teammate 是具有名字、收件箱和独立 Agent Loop 的长期协作者→Teammate 对应官方的 Agent teams：队友有独立上下文、可以互…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 47f1b58f
