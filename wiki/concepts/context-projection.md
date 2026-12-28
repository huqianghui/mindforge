---
title: "上下文投影（Context Projection）"
created: "2026-04-17"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - context-engineering
  - skill-runtime
  - architecture
aliases:
  - "上下文投影"
  - "Context Projection"
  - "按需投影"
related:
  - "[[conjugate-transformation]]"
  - "[[context-engineering]]"
  - "[[context-explosion]]"
---

# 上下文投影（Context Projection）

## 摘要

上下文投影（Context Projection）是解决 Context 爆炸问题的核心机制。核心洞察：context ≠ state。应将完整状态持久化存储（state → 外部存储），按需将必要部分投影为模型上下文（context → 按需投影）。

这一机制对应 Skill Runtime 三层架构中的 Selection Layer（选择层）：State Layer（持久状态）→ Selection Layer（检索/路由/依赖解析）→ Execution Layer（模型只吃必要上下文）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[context-projection-c01]] Context 不等于 State——这是所有 Context 爆炸的根因（待验证 · active）
- [[context-projection-c02]] Selection Layer 是当前 Harness 工具生态的最大瓶颈（待验证 · active）
- [[context-projection-c03]] 文档式加载 vs 能力式加载是范式分界线（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[skill-runtime-c04]] SEP-2640 把 skill 标准化为 MCP Resource——progressive disclosure 三步正是 context projection 的协议化（可用 · active）

**说明本页关联的 Claim**

- 本页 `addresses` [[context-explosion]]：[[context-projection-c01]]
- [[skill-runtime]] `implements` 本页：[[skill-runtime-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-03-22：首次提出 context ≠ state 的核心洞察，定义三层架构。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[context-explosion]] — `addresses` 上下文投影是解决 Context 爆炸的核心机制
- [[context-engineering]] — `implements` Context Engineering 的一种高级做法：状态持久化在外、按需投影成模型上下文
- [[conjugate-transformation]] — `is-a` 投影过程本质上是一种共轭变换（选择性编码）

## 来源日记

- [[Vibe-Coding系列05：大项目落地困局]] — Section 三 Context Projection 的完整定义

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 context-projection `implements` context-engineering；去掉关系 context-projection `extends` context-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 47e588c3
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 context-projection `uses` conjugate-transformation｜—｜改为候选 [[context-projection]] `uses` [[conjugate-transformation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 5772968c
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜新增关系 context-projection `is-a` conjugate-transformation；去掉候选 context-projection `uses` conjugate-transformation｜—｜改类型 [[context-projection]] `uses`→`is-a` [[conjugate-transformation]]；批准关系 [[context-projection]] `is-a` [[conjugate-transformation]]：用户裁决，说明文字就是"投影是一种共轭变换"（2026-12-28 /evolve-wiki 逐条确认）｜校验 e75147a3
