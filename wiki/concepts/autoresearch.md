---
title: "AutoResearch"
created: "2026-04-13"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - ai-research
  - automation
  - karpathy
aliases:
  - "AutoResearch"
  - "自动化研究"
related:
  - "[[agent-loop-architecture]]"
  - "[[bitter-lesson]]"
  - "[[loop-engineering]]"
---

# AutoResearch

## 摘要

AutoResearch（Karpathy 提出）不是"AI 做研究"，而是在受控搜索空间中的自动化爬坡——更接近 AutoML 和进化搜索。与 Ralph Loop 的核心区别在于选择机制：Ralph Loop 只有 done/not-done（可行解查找），AutoResearch 有分数比较、历史最优和回滚（优化搜索）。其五约束设计模式（单一可变面、固定评估、强制预算、diff 迭代、自动回滚）是最可复用的模式。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[autoresearch-c01]] AutoResearch 是受控搜索空间中的自动化爬坡（待验证 · active）
- [[autoresearch-c02]] Ralph Loop 与 AutoResearch 的核心区别是选择机制（待验证 · active）
- [[autoresearch-c03]] AutoResearch vs AutoML 的区别在搜索空间动态性（待验证 · active）
- [[autoresearch-c04]] 五约束设计模式是最可复用的模式（待验证 · active）
- [[autoresearch-c05]] AutoResearch 结构映射到 Agent Runtime（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5

## 关联概念

- [[agent-loop-architecture]] — `uses` AutoResearch 的循环结构本质上是特化的 Agent Loop
- [[bitter-lesson]] — `implements` AutoResearch 体现了 Bitter Lesson 的"计算胜过人工知识"原则（候选）

## 来源日记

- [[AutoResearch概念澄清]] — 概念辨析与架构映射

## 修改记录

- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[autoresearch]] `contrasts` [[loop-engineering]]｜—｜批准关系 [[autoresearch]] `contrasts` [[loop-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9f30b757
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 autoresearch `implements` bitter-lesson｜—｜改为候选 [[autoresearch]] `implements` [[bitter-lesson]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0076116a
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[autoresearch]] `uses` [[agent-loop-architecture]]｜—｜批准关系 [[autoresearch]] `uses` [[agent-loop-architecture]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0076116a
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 autoresearch `contrasts` loop-engineering｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 876df5aa
