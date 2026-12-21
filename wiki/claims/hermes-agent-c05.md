---
title: "Hermes 采用单体持久进程架构，与 OpenClaw 的 Gateway+Node 分布式架构形成对比"
id: hermes-agent-c05
tags:
  - wiki
  - claim
---

### Claim: Hermes 采用单体持久进程架构，与 OpenClaw 的 Gateway+Node 分布式架构形成对比
- **ID**：hermes-agent-c05
- **关于**：[[hermes-agent]]、[[openclaw-agent-gateway]]
- **关于关系**：[[hermes-agent]] `contrasts` [[openclaw-agent-gateway]]；[[openclaw-agent-gateway]] `contrasts` [[hermes-agent]]
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-05-07
- **置信度**：0.8
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：Hermes 单体架构/15+ 平台/SQLite FTS5 本轮未取到官方文档确认

> Hermes 是单 AIAgent 对象包含所有模块（Prompt Builder + LLM Provider + Tool Scheduler + Memory + Skill System + Curator），通过 Gateway 对接 15+ 平台。内存存储使用 SQLite + FTS5 全文索引。OpenClaw 则解耦为 Gateway（控制面）+ Agent Node（执行面），支持多实例横向扩展。
