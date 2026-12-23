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
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-05-07｜支持｜[[Hermes-Agent与OpenClaw对比]]
- **复核**：2026-11-07 待定——依据：Hermes 单体架构/15+ 平台/SQLite FTS5 本轮未取到官方文档确认

> Hermes 是单 AIAgent 对象包含所有模块（Prompt Builder + LLM Provider + Tool Scheduler + Memory + Skill System + Curator），通过 Gateway 对接 15+ 平台。内存存储使用 SQLite + FTS5 全文索引。OpenClaw 则解耦为 Gateway（控制面）+ Agent Node（执行面），支持多实例横向扩展。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 34115779
