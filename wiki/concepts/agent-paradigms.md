---
title: "Agent Paradigms"
created: "2026-04-13"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - agent
  - paradigm
  - react
aliases:
  - "Agent 经典范式"
  - "Plan-and-Solve"
related:
  - "[[agent-loop-architecture]]"
  - "[[harness-engineering]]"
  - "[[skill-pattern]]"
---

# Agent Paradigms

## 摘要

AI Agent 的三种经典范式——ReAct（试错迭代）、Plan-and-Solve（系统规划）、Reflection（自我批评）——直接映射到人类认知策略。成熟的 Agent 系统（如 Claude Code）总是混合使用多种范式并自适应切换。所有 Agent 框架（LangChain、LlamaIndex、AutoGen）本质上只做三件事：定义循环结构、管理上下文、处理异常。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-paradigms-c01]] 三种经典范式映射人类认知策略（待验证 · active）
- [[agent-paradigms-c02]] 成熟 Agent 系统总是混合使用多种范式（待验证 · active）
- [[agent-paradigms-c03]] 所有 Agent 框架本质只做三件事（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[agent-loop-architecture]] — `uses` Agent Loop 是范式执行的运行时载体
- [[harness-engineering]] — `uses` Harness 提供范式切换的系统级支撑（候选）
- [[skill-pattern]] — `contrasts` Agent Pattern 与 Skill Pattern 正交互补（候选）

## 来源日记

- [[Agent范式与人类问题处理模式]] — Agent 范式与人类认知的系统对比

## 修改记录

- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-paradigms `contrasts` skill-pattern｜—｜改为候选 [[agent-paradigms]] `contrasts` [[skill-pattern]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 baafd94b
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-paradigms]] `uses` [[agent-loop-architecture]]｜—｜批准关系 [[agent-paradigms]] `uses` [[agent-loop-architecture]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 baafd94b
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-paradigms `uses` harness-engineering｜—｜改为候选 [[agent-paradigms]] `uses` [[harness-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d54ee2f0
