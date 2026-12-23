---
title: "Code Reuse in Agent Era"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - code-reuse
  - architecture
aliases:
  - "Agent 时代的代码复用"
related:
  - "[[harness-engineering]]"
---

# Code Reuse in Agent Era

## 摘要

Coding Agent 存在结构性复用缺陷：每次会话倾向从头实现功能而非复用已有代码，因为 agent 缺乏项目全局视角。现有框架里，gstack 已在规划流程里内置复用检查（2026-11-24 复核），Superpowers 与 Compound Engineering 是否直接处理本轮未核对。真正的解法是"用架构约束让 agent 不得不复用"——四层防线：CLAUDE.md 架构约束 > FEATURE.md 依赖边界 > Superpowers 流程嵌入复用检查 > Plugin 协作。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[code-reuse-in-agent-era-c01]] Coding Agent 有结构性代码复用缺陷（待验证 · active）
- [[code-reuse-in-agent-era-c02]] 现有框架均未直接解决代码复用（待验证 · outdated）
- [[code-reuse-in-agent-era-c04]] gstack 已在规划流程里内置复用检查——写新代码前先走"复用阶梯"，方案模板必须列出复用了哪些现有代码与模式（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[code-reuse-four-layer-defense-c01]] 四层防线是代码复用的真正解法（可用 · active）

**说明本页关联的 Claim**

- [[code-reuse-four-layer-defense]] `implements` 本页：[[code-reuse-four-layer-defense-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/revalidate——2 条确认（结构性复用缺陷、四层防线）、1 条退役（"现有框架均未直接解决"，gstack 已内置复用阶梯），新增 gstack 现状一条；摘要同步修改。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 3

## 关联概念

- [[harness-engineering]] — `part-of` CLAUDE.md 架构约束是 Harness Engineering 的一部分
- [[architecture-constraint-over-agent-learning]] — `grounds` 为这个决策提供问题定义：Agent 时代代码复用为什么难

## 来源日记

- [[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]] — Coding Agent 代码复用问题分析与解法

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 code-reuse-in-agent-era `grounds` architecture-constraint-over-agent-learning｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 5c68b50d
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 code-reuse-in-agent-era `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 5c68b50d
