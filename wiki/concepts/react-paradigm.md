---
title: "ReAct 范式（ReAct Paradigm）"
created: "2026-04-17"
updated: "2026-12-15"
tags:
  - wiki
  - concept
  - agent
  - paradigm
  - reasoning
  - action
aliases:
  - "ReAct 范式"
  - "ReAct Paradigm"
  - "ReAct"
  - "Reason + Act"
related:
  - "[[agent-loop-architecture]]"
  - "[[agent-paradigms]]"
  - "[[feedback-loop]]"
  - "[[negative-feedback]]"
  - "[[oa-rag]]"
---

# ReAct 范式（ReAct Paradigm）

## 摘要

ReAct（Reason + Act）由 Yao 等人于 2022 年提出，是 AI Agent 最基础的运行范式。核心模式为 Thought → Action → Observation 循环——Agent 边想边做，每一步的观察结果修正下一步的思考。它对应人类"试错迭代"的认知模式，是理解所有 Agent Loop 架构的入口概念。

ReAct 与 Plan-and-Solve、Reflection 构成 Agent 三种经典范式，分别对应人类的试错、规划、反思三种认知策略。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[react-paradigm-c01]] ReAct 对应人类"试错迭代"认知模式（待验证 · active）
- [[react-paradigm-c02]] ReAct 是 Agent Loop 的最小完备形式（待验证 · active）
- [[react-paradigm-c03]] ReAct 的 Skill 组合可由 Google 五种 Pattern 解构（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[oa-rag-c02]] 架构是三段 Agent 加一个本体服务——先不查、自己想一遍；ReAct 循环每步写一条 DESCRIBE / ASK / SELECT（每题最多 10 次）；最后丢掉报错和空结果、用证据摘要作答并列出引用与依据强度。服务做四件事：推论预先物化、概念卡片、名称对齐、查不到时的兜底检索（可用 · active）

**说明本页关联的 Claim**

- [[oa-rag]] `uses` 本页：[[oa-rag-c02]]
- 本页 `implements` [[agent-loop-architecture]]：[[react-paradigm-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-03-25：首次系统对比三种范式与人类认知模式的映射。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[agent-paradigms]] — `is-a` 一种 Agent 范式（三种经典范式之一）：思考、行动、观察循环
- [[agent-loop-architecture]] — `implements` ReAct 的 T-A-O 循环是 Agent Loop 的最小实现
- [[feedback-loop]] — `uses` ReAct 每步 Observation 构成微观反馈闭环
- [[negative-feedback]] — `uses` 每次 Observation 与预期的偏差驱动下一步 Thought

## 来源日记

- [[Agent范式与人类问题处理模式]] — ReAct 范式完整定义与人类认知对应
- [[从Skill-Pattern到Agent-Runtime]] — ReAct 与 Skill Pattern 的组合关系

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 react-paradigm `is-a` agent-paradigms；去掉关系 react-paradigm `part-of` agent-paradigms｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 9dcbcdcb
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[react-paradigm]] `uses` [[feedback-loop]]｜—｜批准关系 [[react-paradigm]] `uses` [[feedback-loop]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9dcbcdcb
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[react-paradigm]] `uses` [[negative-feedback]]｜—｜批准关系 [[react-paradigm]] `uses` [[negative-feedback]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9dcbcdcb
