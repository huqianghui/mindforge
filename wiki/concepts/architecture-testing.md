---
title: "Architecture Testing"
created: "2026-04-23"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - architecture
  - testing
  - vibe-coding
aliases:
  - "架构测试"
  - "可执行架构约束"
  - "Executable Architecture Constraints"
related:
  - "[[harness-quality-gate]]"
  - "[[fitness-functions]]"
  - "[[harness-engineering]]"
---

# Architecture Testing

## 摘要

Architecture Testing（架构测试）是通过可执行的规则引擎对代码结构施加约束的工程实践。其代表工具 ArchUnit 本质上不是测试框架，而是**可执行的架构约束系统**——借用 JUnit 运行环境的静态分析规则引擎，更接近 ESLint 之于 JavaScript 的关系。在 AI Agent 辅助编码（Vibe Coding）时代，LLM 高速生成代码加速了架构腐蚀，架构测试成为 Harness Engineering 质量门禁中不可或缺的一环。

多语言工具生态已形成：Java（ArchUnit/Taikai）、TypeScript（ArchUnitTS/dependency-cruiser/Sheriff）、Python（PyTestArch/Tach）、.NET（NetArchTest/ArchUnitNET）、跨语言（Semgrep/Baseline）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[architecture-testing-c01]] ArchUnit 不是测试框架，而是借用 JUnit 运行环境的静态分析规则引擎（待验证 · active）
- [[architecture-testing-c02]] Vibe Coding 时代架构腐蚀加速，架构约束从可选变为刚需（待验证 · active）
- [[architecture-testing-c03]] 完整架构质量体系需要四层协作——从格式到约束到分析到 AI Review（待验证 · active）
- [[architecture-testing-c04]] Baseline MCP Server 是专为 Vibe Coding 时代设计的架构门禁（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[harness-quality-gate-c02]] ArchUnit 是 Java 架构测试的标准工具，Python/JS 有对应替代（可用 · active）

**说明本页关联的 Claim**

- [[four-layer-architecture-quality-gate]] `implements` 本页：[[architecture-testing-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、确认 1

## 关联概念

- [[harness-quality-gate]] — `part-of` 架构测试是 Harness 质量门禁第 2 维度（架构验证）
- [[fitness-functions]] — `implements` 架构测试是适应度函数的具体实现手段之一
- [[harness-engineering]] — `uses` 架构约束是 Harness Engineering 约束系统的重要组成（候选）

## 来源日记

- [[2026-04-23-周四]] — Vibe Coding 系列11：架构测试全景文章撰写

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 architecture-testing `part-of` harness-quality-gate｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 6140daeb
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[architecture-testing]] `implements` [[fitness-functions]]｜—｜批准关系 [[architecture-testing]] `implements` [[fitness-functions]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6140daeb
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 architecture-testing `uses` harness-engineering｜—｜改为候选 [[architecture-testing]] `uses` [[harness-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d1dff8c4
