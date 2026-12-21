---
title: "Hermes Agent"
created: "2026-05-07"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - agent
  - self-improving
  - skill-lifecycle
aliases:
  - "Hermes"
  - "Nous Research Agent"
  - "Skill Curator"
related:
  - "[[agent-zero]]"
  - "[[ai-skill-formation]]"
  - "[[continual-self-improving-ai]]"
  - "[[openclaw-agent-gateway]]"
  - "[[orchestrator-pattern-multi-agent]]"
  - "[[skill-hub-ecosystem]]"
---

# Hermes Agent

## 摘要

Hermes Agent 是 Nous Research 于 2026 年 2 月开源的自主 AI Agent 框架（Python，MIT），核心理念为"The agent that grows with you"——强调持久运行与自我学习。区别于 OpenClaw 的多 Agent 分布式架构，Hermes 采用**单体持久进程**设计，内置 Skill 自动生成循环和 Curator 生命周期管理系统。其独特之处在于：每 15 次工具调用自动回顾和总结可复用模式为 Skill，Curator 系统跟踪 Skill 使用频率并管理 `active → stale → archived` 生命周期流转。这使 Hermes 成为当前唯一具备**工程级 Skill 自我演化闭环**的开源 Agent 框架。

## Claims

### Claim: Hermes Skill 自动生成由复杂任务、错误恢复、用户纠正等事件触发，非 cron 定时
- **ID**：hermes-agent-c01
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Hermes 官方 skills 文档（经 https://ssojet.com/blog/hermes-agent-self-evolving-skills 转述）：创建触发为完成 5+ 次工具调用的复杂任务、错误恢复后或用户纠正后；"每 15 次"仅见于第三方 https://www.news.aakashg.com/p/hermes-agent-guide

> **现行结论（2026-11-07 修订）**：skill 由 skill_manage 在完成 5+ 工具调用的复杂任务、错误恢复、用户纠正后触发创建，属事件/启发式驱动而非 cron；"每 15 次"降为第三方说法
>
> 以下为原记录：
> 每 15 次工具调用（tool calls），Agent 暂停执行流回顾本次会话中成功的工具链模式，异步 fork 辅助 AIAgent 实例生成 Skill 文件到 `~/.hermes/skills/`。这是启发式机制而非固定定时任务。来源：Hermes Agent Guide for PMs + 官方文档。

### Claim: Curator 系统管理 Agent 自动创建的 Skill 生命周期（active → stale → archived）
- **ID**：hermes-agent-c02
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Hermes 官方 Curator 文档 https://hermes-agent.nousresearch.com/docs/user-guide/features/curator：interval 168h(7天)、min_idle 2h、只管 agent-created skill、永不自动删除只归档

> Curator 跟踪每个 Skill 的查看次数、使用次数、修补次数。触发条件：距上次运行 7+ 天 且 Agent 空闲 2+ 小时。会 fork 辅助 LLM 实例进行审查，提出合并建议或修补 drift。永不自动删除，最坏是归档（可恢复）。仅审查 Agent 自动创建的 Skill，不动 bundled 和 hub-installed 的。来源：Hermes 官方 Curator 文档。

### Claim: Hermes 支持手动触发 Skill 生成（skill_manage 工具 + CLI + 对话指令）
- **ID**：hermes-agent-c03
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Hermes skill_manage 含 create/patch/edit/delete/write_file/remove_file 六个动作，Curator 文档 https://hermes-agent.nousresearch.com/docs/user-guide/features/curator ；https://blog.dailydoseofds.com/p/hermes-agent-masterclass；hub skill 来自 agentskills.io

> 除自动学习循环外，Skill 生成可通过多种方式手动触发：直接在 `~/.hermes/skills/` 下手写 SKILL.md、对话中告诉 Agent "save this as a skill"（调用 skill_manage 工具）、从 agentskills.io 安装（hermes skills install）、或在 config.yaml 中调整学习循环参数。来源：Hermes Creating Skills 官方文档。

### Claim: Hermes 的 Skill Validation（自动化质量检查）尚未完善（Issue #416）
- **ID**：hermes-agent-c04
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-05-07
- **置信度**：0.7
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：Issue #416 存在（https://github.com/NousResearch/hermes-agent/issues/416，标题 Skill Validation & Linting），但检索摘录未显示其当前开闭状态与是否已落地

> 当前 skill_manage 创建 Skill 时缺少自动化质量检查（Python 语法验证、YAML 格式校验等）。社区正在通过 GitHub Issue #416 推进 Skill Linting 功能。当前最佳实践是 `hermes curator run --dry-run` 预览 + 手动 pin 验证过的 Skill。

### Claim: Hermes 采用单体持久进程架构，与 OpenClaw 的 Gateway+Node 分布式架构形成对比
- **ID**：hermes-agent-c05
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-05-07
- **置信度**：0.8
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：Hermes 单体架构/15+ 平台/SQLite FTS5 本轮未取到官方文档确认

> Hermes 是单 AIAgent 对象包含所有模块（Prompt Builder + LLM Provider + Tool Scheduler + Memory + Skill System + Curator），通过 Gateway 对接 15+ 平台。内存存储使用 SQLite + FTS5 全文索引。OpenClaw 则解耦为 Gateway（控制面）+ Agent Node（执行面），支持多实例横向扩展。

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2、待定 2

## 关联概念

- [[continual-self-improving-ai]] — `implements` Hermes 是持续自我改进 AI 理念的工程实现
- [[openclaw-agent-gateway]] — `contrasts` 单体 vs 分布式两种 Agent 架构路线
- [[skill-hub-ecosystem]] — `part-of` Hermes 的 agentskills.io 是 Skill Hub 生态的一部分
- [[ai-skill-formation]] — `extends` Skill 自动生成是 AI Skill Formation 的工程化落地
- [[agent-zero]] — `contrasts` 三种 Agent 哲学光谱中的极端自主端
- [[orchestrator-pattern-multi-agent]] — `contrasts` Hermes 采用单体 + 子代理模式，而非 Orchestrator Pattern

## 来源日记

- [[Hermes-Agent与OpenClaw对比]] — Hermes Agent vs OpenClaw 深度技术对比文章
