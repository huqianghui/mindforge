---
title: "Three-Layer Plugin Architecture"
created: "2026-04-13"
updated: "2026-12-20"
tags:
  - wiki
  - concept
  - gsd
  - superpowers
  - gstack
  - architecture
aliases:
  - "GSD + Superpowers + gstack 三层架构"
related:
  - "[[claude-code-extension-system]]"
  - "[[harness-engineering]]"
---

# Three-Layer Plugin Architecture

## 摘要

GSD + Superpowers + gstack 构成三层插件架构，各有明确定位：GSD 管"做对的事情"（Spec + Phase + State + Context），Superpowers 管"做事情的方法对"（Engineering Practices），gstack 管"做完能交付"（External World）。三者不是"装更多插件"，而是需要设计清晰的职责边界和交接协议。必须用 CLAUDE.md 声明式路由规则消除 skill 匹配歧义。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[three-layer-plugin-architecture-c01]] Superpowers 是 workflow-first，gstack 是 tool-first（可用 · active）
- [[three-layer-plugin-architecture-c03]] 没有一个框架能独立覆盖全链路（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[gsd-five-step-workflow-c01]] 三层定位——GSD/Superpowers/gstack（可用 · active）
- [[gsd-five-step-workflow-c02]] 必须用 CLAUDE.md 声明式路由消除 skill 匹配歧义（可用 · active）

**说明本页关联的 Claim**

- [[gsd-five-step-workflow]] `part-of` 本页：[[gsd-five-step-workflow-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 3、待定 1
- 2026-12-20：/loop-revalidate（Loop⑥）——确认 1（三层定位：GSD Core / Superpowers / gstack 官方自我定位与原文一致，0.8→0.9；上一轮复核为 11-07 待定，留作历史）

## 关联概念

- [[harness-engineering]] — `implements` 用插件职责划分、交接协议和 CLAUDE.md 声明式路由落实 Harness 设计
- [[claude-code-extension-system]] — `uses` 三层架构基于 Claude Code 扩展体系

## 来源日记

- [[Vibe-Coding系列08：三层插件架构|Vibe Coding系列08]] — GSD + Superpowers + gstack 三层分析
- [[Vibe-Coding系列09：开源框架融合实践|Vibe Coding系列09]] — 框架融合与路由

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 three-layer-plugin-architecture `implements` harness-engineering；去掉关系 three-layer-plugin-architecture `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 e484de3b
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[three-layer-plugin-architecture]] `uses` [[claude-code-extension-system]]｜—｜批准关系 [[three-layer-plugin-architecture]] `uses` [[claude-code-extension-system]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e484de3b
