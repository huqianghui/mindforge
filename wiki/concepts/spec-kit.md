---
title: "Spec Kit"
created: "2026-07-21"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - tool
  - ai-coding
aliases:
  - "spec-kit"
  - "GitHub Spec Kit"
related:
  - "[[spec-driven-development]]"
  - "[[harness-engineering]]"
---

# Spec Kit

## 摘要

Spec Kit 是 GitHub 开源的 SDD（Spec-Driven Development）工具链：十个斜杠命令组成四阶段工作流（Governance / Design / Verification / Execution），把规格驱动方法论编译成 AI 编码 Agent 可执行的命令序列。核心设计包括 Constitution 项目记忆、checklist 作为"英文的单元测试"、以 feature.json 记录 active feature 的隐式状态模型（并行靠 worktree 隔离，不再等同于 Git 分支），以及面向多 Agent 协作的任务分发扩展。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[spec-kit-c01]] 十命令四阶段——SDD 方法论被编译成命令序列（可用 · active）
- [[spec-kit-c02]] checklist 是"Unit tests for English"（可用 · active）
- [[spec-kit-c03]] Constitution 是 Workflow 层项目记忆，与 System Prompt 层是层级错配关系（可用 · active）
- [[spec-kit-c04]] Active Feature 是隐式状态，并行靠 Worktree 隔离，不再等同于 Branch（可用 · active）
- [[spec-kit-c05]] Scope 粒度——一个 User Value 一个 Spec，Task 约等于可独立提 PR 单元（待验证 · active）

**说明本页关联的 Claim**

- 本页 `implements` [[spec-driven-development]]：[[spec-kit-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c04）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 2、确认 2
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（checklist 即 "Unit Tests for English"，官方模板 0.8→0.9）；"Active Feature 隐式状态"拟修订（taskstoissues 移出核心、新增并发 agent 的环境变量），进 LOOP_STATE 待审

## 关联概念

- [[spec-driven-development]] — `implements` Spec Kit 是 SDD 方法论的官方工具实现
- [[harness-engineering]] — `implements` 命令模板 + 确定性脚本门禁是 Harness 工程在开发流程上的实现

## 来源日记

- [[Spec-Kit系列01：整体认识]] — 十命令工作流与协作扩展（2026-07-20）
- [[Spec-Kit系列00：SDD、TDD与V-Model融合]] — Constitution 与 V-Model 扩展背景（2026-07-20）

## 修改记录

- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[spec-kit]] `implements` [[harness-engineering]]｜—｜批准关系 [[spec-kit]] `implements` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 83758c39
