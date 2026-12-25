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
  - "[[skill-pattern]]"
---

# Hermes Agent

## 摘要

Hermes Agent 是 Nous Research 于 2026 年 2 月开源的自主 AI Agent 框架（Python，MIT），核心理念为"The agent that grows with you"——强调持久运行与自我学习。区别于 OpenClaw 的多 Agent 分布式架构，Hermes 采用**单体持久进程**设计，内置 Skill 自动生成循环和 Curator 生命周期管理系统。其独特之处在于：每 15 次工具调用自动回顾和总结可复用模式为 Skill，Curator 系统跟踪 Skill 使用频率并管理 `active → stale → archived` 生命周期流转。这使 Hermes 成为当前唯一具备**工程级 Skill 自我演化闭环**的开源 Agent 框架。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[hermes-agent-c01]] Hermes Skill 自动生成由复杂任务、错误恢复、用户纠正等事件触发，非 cron 定时（可用 · active）
- [[hermes-agent-c02]] Curator 系统管理 Agent 自动创建的 Skill 生命周期（active → stale → archived）（可用 · active）
- [[hermes-agent-c03]] Hermes 支持手动触发 Skill 生成（skill_manage 工具 + CLI + 对话指令）（可用 · active）
- [[hermes-agent-c04]] Hermes 的 Skill Validation（自动化质量检查）尚未完善（Issue #416）（可用 · active）
- [[hermes-agent-c05]] Hermes 采用单体持久进程架构，与 OpenClaw 的 Gateway+Node 分布式架构形成对比（待验证 · stale）

**说明本页关联的 Claim**

- 本页 `contrasts` [[openclaw-agent-gateway]]：[[hermes-agent-c05]]
- 本页 `uses` [[skill-pattern]]：[[hermes-agent-c01]]、[[hermes-agent-c02]]、[[hermes-agent-c03]]、[[hermes-agent-c04]]
- [[openclaw-agent-gateway]] `contrasts` 本页：[[hermes-agent-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2、待定 2

## 关联概念

- [[continual-self-improving-ai]] — `implements` Hermes 是持续自我改进 AI 理念的工程实现
- [[openclaw-agent-gateway]] — `contrasts` 单体 vs 分布式两种 Agent 架构路线
- [[agent-zero]] — `contrasts` 三种 Agent 哲学光谱中的极端自主端
- [[orchestrator-pattern-multi-agent]] — `contrasts` Hermes 采用单体 + 子代理模式，而非 Orchestrator Pattern（候选）
- [[skill-pattern]] — `uses` 复杂任务、错误恢复、用户纠正等事件触发自动生成 skill

## 来源日记

- [[Hermes-Agent与OpenClaw对比]] — Hermes Agent vs OpenClaw 深度技术对比文章

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 hermes-agent `extends` ai-skill-formation；去掉关系 hermes-agent `part-of` skill-hub-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 53aa8087
- 2026-12-25 14:43｜人工（/edge-claims 确认）｜批准关系 [[hermes-agent]] `contrasts` [[agent-zero]]｜—｜批准关系 [[hermes-agent]] `contrasts` [[agent-zero]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 53aa8087
- 2026-12-25 14:43｜人工（/edge-claims 确认）｜改回候选 hermes-agent `contrasts` orchestrator-pattern-multi-agent｜—｜改为候选 [[hermes-agent]] `contrasts` [[orchestrator-pattern-multi-agent]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1c9acae0
- 2026-12-25 14:43｜人工（/edge-claims 确认）｜批准关系 [[hermes-agent]] `implements` [[continual-self-improving-ai]]｜—｜批准关系 [[hermes-agent]] `implements` [[continual-self-improving-ai]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1c9acae0
