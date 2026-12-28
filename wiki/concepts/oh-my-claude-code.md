---
title: "oh-my-claude-code (OMC)"
created: "2026-04-13"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - claude-code
  - multi-agent
  - orchestration
aliases:
  - "OMC"
  - "oh-my-claude-code"
related:
  - "[[claude-code-agent-subagent]]"
  - "[[harness-engineering]]"
  - "[[terminal-multiplexer-for-ai]]"
---

# oh-my-claude-code (OMC)

## 摘要

oh-my-claude-code（OMC）是一个多 Agent 编排框架，核心命题是"不是让一个 Claude 扮演不同角色，而是让多个 Agent（包括不同模型）真正并行协作"。与 Superpowers/gstack/GSD 的"结构化 prompt + workflow 模板在同一实例切换角色"本质不同。agent 目录按车道分组，Domain Specialists 一组把测试策略、质量、设计、文档等领域判断写进角色提示；当前主流程是 plan → execute → review → verify，另有 team、autopilot、ralph 等可直接调用的流程（2026-12-28 复核）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[oh-my-claude-code-c01]] OMC 的核心命题是多 Agent 真正并行协作（可用 · active）
- [[oh-my-claude-code-c02]] OMC 把专职 agent 分车道编入目录，Domain Specialists 一组把测试策略、质量、设计、文档、依赖评估等领域判断写进角色提示（待验证 · active）
- [[oh-my-claude-code-c03]] OMC Autopilot 与 Superpowers 的核心体验差异（可用 · active）
- [[oh-my-claude-code-c04]] Autopilot 是阶段可配置的工作流，各阶段可指定 executor（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[llm-wiki-c04]] 个人知识编译实践的核心流程是 Obsidian 日记 → OMC 编排 → Wiki 概念页（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——修订 1（Domain 车道：去掉"最独特"，按仓库 AGENTS.md 与 CLAUDE.md 改写；上次 2026-11-07 待定，未查到 Domain 车道）；摘要同步
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、待定 1

## 关联概念

- [[claude-code-agent-subagent]] — `uses` OMC 基于 Claude Code 的 Agent/Subagent 架构
- [[harness-engineering]] — `implements` OMC 是 Harness Engineering 理念的高层封装
- [[terminal-multiplexer-for-ai]] — `uses` tmux/cmux 为 OMC 多 Agent 并行提供终端基础设施

## 来源日记

- [[Vibe-Coding系列10：oh-my-claude-code|Vibe Coding系列10]] — OMC 多 Agent 编排深度分析

## 修改记录

- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[oh-my-claude-code]] `implements` [[harness-engineering]]｜—｜批准关系 [[oh-my-claude-code]] `implements` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1803b11b
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[oh-my-claude-code]] `uses` [[claude-code-agent-subagent]]｜—｜批准关系 [[oh-my-claude-code]] `uses` [[claude-code-agent-subagent]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1803b11b
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[oh-my-claude-code]] `uses` [[terminal-multiplexer-for-ai]]｜—｜批准关系 [[oh-my-claude-code]] `uses` [[terminal-multiplexer-for-ai]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1803b11b
