---
title: "Framework Selection"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - vibe-coding
  - framework
  - gsd
  - superpowers
aliases:
  - "Vibe Coding 框架选型"
related:
  - "[[three-layer-plugin-architecture]]"
  - "[[agent-framework]]"
---

# Framework Selection

## 摘要

Vibe Coding 框架选型的核心原则：规范驱动框架（GSD/SpecKit/OpenSpec）解决"做什么"，方法论框架（Superpowers）解决"怎么做"——两者互补不可互替。GSD/SpecKit/OpenSpec 功能高度重叠只能三选一。项目复杂度应按"需要同时保持在 Context 中的关联信息量"而非代码行数来定级。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
（本页暂无以它为主页面的 Claim）

**也关于本页的 Claim**（主页面在别处）

- [[gsd-project-scale-selection-c01]] 项目复杂度应按 Context 信息量而非代码行数定级（待验证 · active）
- [[gsd-project-scale-selection-c02]] L1 项目不存在 Context Rot，GSD 是纯开销（待验证 · active）
- [[gsd-project-scale-selection-c03]] L2 项目是 GSD 的"甜蜜点"（待验证 · active）
- [[spec-driven-vs-methodology-framework-c01]] 规范驱动与方法论框架互补不可互替（待验证 · active）
- [[spec-driven-vs-methodology-framework-c02]] GSD/SpecKit/OpenSpec 只能三选一（可用 · active）

**说明本页关联的 Claim**

- [[gsd-project-scale-selection]] `implements` 本页：[[gsd-project-scale-selection-c02]]、[[gsd-project-scale-selection-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 4

## 关联概念

- [[three-layer-plugin-architecture]] — `produces` 框架选型的三层架构方案
- [[spec-driven-vs-methodology-framework]] — `grounds` 这个框架取舍的概念基础

## 来源日记

- [[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]] — 框架选型分析
- [[Vibe-Coding系列06：GSD项目规模分级|Vibe Coding系列06]] — 项目复杂度分级

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 framework-selection `grounds` spec-driven-vs-methodology-framework｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 e9699c9e
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 framework-selection `contrasts` agent-framework｜—｜改为候选 [[framework-selection]] `contrasts` [[agent-framework]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d1d42e71
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[framework-selection]] `produces` [[three-layer-plugin-architecture]]｜—｜批准关系 [[framework-selection]] `produces` [[three-layer-plugin-architecture]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d1d42e71
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 framework-selection `contrasts` agent-framework｜—｜退役 [[framework-selection]] `contrasts` [[agent-framework]]：同名不同物是消歧，不是关系；消歧句已在 agent-framework 正文（2026-12-28 /evolve-wiki 逐条确认）｜校验 e18d2985
