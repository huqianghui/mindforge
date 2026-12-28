---
title: "Context Explosion"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - context
  - scaling
  - agent
aliases:
  - "Context 爆炸"
  - "上下文爆炸"
related:
  - "[[context-engineering]]"
  - "[[framework-selection]]"
  - "[[gsd-project-scale-selection]]"
  - "[[harness-engineering]]"
  - "[[spec-driven-vs-methodology-framework]]"
---

# Context Explosion

## 摘要

Context 爆炸是当前所有 Spec/Workflow 框架（GSD、Superpowers、OpenSpec）面临的核心 scaling 问题。早期版本的根因是把 context 当 state——规划与状态文档整体读进主会话；GSD 迁到 GSD Core 后已改成重活放进全新上下文的 subagent、STATE.md / CONTEXT.md 跨会话保存（2026-12-28 复核）。GSD 的规划与状态文档随计划增多而变长（执行层每个任务是全新的 subagent 上下文；项目已迁到 GSD Core，子 agent 只拿紧凑上下文，剩下的风险是主协调会话上下文增长，2026-11-24 复核）；Superpowers 在大功能时主协调会话的上下文也会爆炸；OpenSpec 的 Delta 模式只是将一次性爆 context 变成多次局部爆。正确做法是 state 外部存储 + context 按需投影（projection）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[context-explosion-c01]] GSD 仅在规划与状态文档层采用全量上下文拼接模式（可用 · active）
- [[context-explosion-c02]] 2026-04 版 GSD 在 L3+ 项目中面临 context 爆炸、更像 checklist pipeline 而非 skill system；迁到 GSD Core 后这条只剩主协调会话的上下文增长（待验证 · active）
- [[context-explosion-c03]] Superpowers 的核心错位是“用文本分解解决计算分解问题”——大功能里真正撑爆的是主协调会话的上下文（待验证 · active）
- [[context-explosion-c04]] OpenSpec Delta 模式只是改变了爆炸时间分布（待验证 · active）
- [[context-explosion-c05]] 所有框架共享错误假设 context = state（待验证 · outdated）
- [[context-explosion-c06]] CoT 软回溯是推理模型烧 token 与"陷在错误框架出不来"的一种机制解释（推断）（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[context-projection-c01]] Context 不等于 State——这是所有 Context 爆炸的根因（待验证 · active）

**说明本页关联的 Claim**

- [[context-projection]] `addresses` 本页：[[context-projection-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：降级 1（c06）
- 2026-12-28：/revalidate——退役 1（"所有框架共享 context = state"：GSD Core 已用全新上下文 subagent 加 STATE.md 跨会话保存；上次 2026-11-07 长效）；摘要同步
- 2026-11-24：/revalidate——GSD 一条降级 0.8 → 0.6（执行层是每任务新上下文）、OpenSpec 一条确认、Superpowers 一条修订（爆的是主协调会话）；摘要同步修改。
- 2026-11-24：/revalidate 第二批——GSD 在 L3+ 爆 context 一条降级 0.7 → 0.5（GSD Core 已改成紧凑上下文 + skill，剩下主协调会话增长），摘要同步。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 4、长效 1

## 关联概念

- [[context-engineering]] — `constrains` Context Engineering 的核心挑战之一
- [[harness-engineering]] — `part-of` Context 管理是 Harness 的关键能力
- [[framework-selection]] — `constrains` Context 爆炸影响框架选型决策
- [[gsd-project-scale-selection]] — `constrains` Context 爆炸是 L3/L4 项目的核心挑战
- [[spec-driven-vs-methodology-framework]] — `constrains` Context 爆炸影响框架选型的关键约束

## 来源日记

- [[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]] — Context 爆炸问题的系统分析

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 context-explosion `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 db04599d
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[context-explosion]] `constrains` [[context-engineering]]｜—｜批准关系 [[context-explosion]] `constrains` [[context-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 db04599d
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[context-explosion]] `constrains` [[framework-selection]]｜—｜批准关系 [[context-explosion]] `constrains` [[framework-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 db04599d
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[context-explosion]] `constrains` [[gsd-project-scale-selection]]｜—｜批准关系 [[context-explosion]] `constrains` [[gsd-project-scale-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 db04599d
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[context-explosion]] `constrains` [[spec-driven-vs-methodology-framework]]｜—｜批准关系 [[context-explosion]] `constrains` [[spec-driven-vs-methodology-framework]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 db04599d
