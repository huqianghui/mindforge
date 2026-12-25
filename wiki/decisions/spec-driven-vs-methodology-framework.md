---
title: "规范驱动 vs 方法论框架：Vibe Coding 工具选型"
created: "2026-04-13"
updated: "2026-12-06"
tags:
  - wiki
  - decision
  - vibe-coding
  - framework
decision_status: "active"
related_concepts:
  - "[[framework-selection]]"
  - "[[three-layer-plugin-architecture]]"
related_methods:
  - "[[gsd-project-scale-selection]]"
  - "[[gsd-five-step-workflow]]"
related:
  - "[[spec-driven-development]]"
---

# 规范驱动 vs 方法论框架：Vibe Coding 工具选型

## 背景

Vibe Coding 生态中存在多个框架（GSD、SpecKit、OpenSpec、Superpowers），容易陷入"装更多插件"的陷阱。需要明确每类框架的定位和选型原则。

## 选项分析

### 选项 A: 只用规范驱动框架（GSD/SpecKit/OpenSpec）

- **优势**：解决"做什么"，提供 Spec 管理
- **劣势**：不管"怎么做"，缺少工程实践引导
- **适用条件**：需求管理是主要瓶颈时

### 选项 B: 只用方法论框架（Superpowers）

- **优势**：解决"怎么做"，工程最佳实践
- **劣势**：不管"做什么"，缺少需求结构化
- **适用条件**：需求已清晰，执行质量是瓶颈时

### 选项 C: 规范驱动 + 方法论互补

- **优势**："做什么" + "怎么做"完整覆盖
- **劣势**：需要设计清晰的职责边界和路由规则，否则 skill 匹配产生歧义
- **适用条件**：L2+ 项目

## 决策结论

- **选择**：规范驱动 + 方法论互补（选项 C），且 GSD/SpecKit/OpenSpec 只能三选一
- **理由**：两类框架解决不同问题，互补不可互替。三个规范驱动框架功能高度重叠，只能选一个
- **放弃理由**：单独使用任何一类都有覆盖盲区
- **前提假设**：必须用 CLAUDE.md 声明式路由消除 skill 匹配歧义——如果路由规则不明确，多框架共存会导致混乱

## 影响范围

- **受影响的概念**：[[framework-selection]]、[[three-layer-plugin-architecture]]
- **受影响的方法**：[[gsd-project-scale-selection]]（框架选型决策框架）、[[gsd-five-step-workflow]]（GSD 具体流程）

## 验证状态

- **验证方式**：在 L2 级项目中使用 GSD + Superpowers 组合，对比单独使用的效果
- **当前状态**：部分验证（Vibe Coding 系列文章中有分析，个人实践有限）
- **验证证据**：Vibe Coding 系列 04/08/09 的分析支持此决策
- **复核提醒**：截至 2026-09-12 证据全部过线（stale，最近证据停 2026-04-13）、待用户复核；decision_status 是否调整由用户裁决，本次维护未变更。另有 2026-08-08 观察项遗留未处理：本页与 [[spec-driven-development]] / [[spec-kit]] 深度页零关联，建议下轮补关联评估（本轮未直接改动，留待裁决）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[spec-driven-vs-methodology-framework-c01]] 规范驱动与方法论框架互补不可互替（待验证 · active）
- [[spec-driven-vs-methodology-framework-c02]] GSD/SpecKit/OpenSpec 只能三选一（可用 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-07：/revalidate 全库复核（证据分类）——长效 1、待定 1
- 2026-12-06：/loop-revalidate（Loop⑥）——待定 1（"只能三选一"仍无官方表述，组合用法只见第三方；连续两轮待定，建议用户裁决）

## 关联概念

- [[spec-driven-development]] — `belongs-to` 规范驱动开发相关的框架取舍：方法论框架与规范驱动工具怎么选
- [[three-layer-plugin-architecture]] — `produces` 决策产物：GSD + Superpowers + gstack 三层架构

## 关联方法

- [[gsd-project-scale-selection]] — `produces` 基于此决策的框架选型方法
- [[gsd-five-step-workflow]] — `produces` 基于此决策的 GSD 执行流程

## 来源

- [[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]] — 框架选型分析
- [[Vibe-Coding系列08：三层插件架构|Vibe Coding系列08]] — 三层架构定位
- [[Vibe-Coding系列09：开源框架融合实践|Vibe Coding系列09]] — 框架融合与路由

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 spec-driven-vs-methodology-framework `grounds` framework-selection｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 d9c217e4
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 spec-driven-vs-methodology-framework `part-of` spec-driven-development｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 d9c217e4
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜新增关系 spec-driven-vs-methodology-framework `belongs-to` spec-driven-development；去掉关系 spec-driven-vs-methodology-framework `part-of` spec-driven-development｜—｜决策归属改用 belongs-to：决策不是概念的组成部分，单独成一种不传递的关系（用户裁决 2026-12-23）｜校验 8132b5e7
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[spec-driven-vs-methodology-framework]] `produces` [[gsd-five-step-workflow]]｜—｜批准关系 [[spec-driven-vs-methodology-framework]] `produces` [[gsd-five-step-workflow]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8132b5e7
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[spec-driven-vs-methodology-framework]] `produces` [[gsd-project-scale-selection]]｜—｜批准关系 [[spec-driven-vs-methodology-framework]] `produces` [[gsd-project-scale-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8132b5e7
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[spec-driven-vs-methodology-framework]] `produces` [[three-layer-plugin-architecture]]｜—｜批准关系 [[spec-driven-vs-methodology-framework]] `produces` [[three-layer-plugin-architecture]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8132b5e7
