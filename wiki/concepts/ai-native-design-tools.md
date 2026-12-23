---
title: "AI-Native Design Tools"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - design
  - pencil
  - excalidraw
  - draw-io
aliases:
  - "AI 原生设计工具"
related:
  - "[[ai-native-pipeline]]"
  - "[[model-context-protocol]]"
---

# AI-Native Design Tools

## 摘要

AI-Native 设计工具正在改变设计-开发协作模式。Pencil 的核心差异化在于通过原生 MCP 将设计画布暴露给 Claude Code，实现"AI 在画布上设计，人类微调"（vs Figma 的"人类设计，AI 辅助"）。Excalidraw（手绘草图风格）和 Draw.io（专业工程风格）互补——推荐工作流是"先用 Excalidraw 快速草图，再用 Draw.io 出正式架构图"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ai-native-design-tools-c01]] Pencil 通过 MCP 实现 AI 主导设计（0.75 · active）
- [[ai-native-design-tools-c02]] Excalidraw 与 Draw.io 互补（0.5 · active）
- [[ai-native-design-tools-c03]] AI 在画布上设计要有"操作、截图、对照"的闭环——先读画布状态、设计指南和可用组件，再批量操作、截图验证、重复；生成代码时沿用项目已有的框架与样式方案，颜色走 CSS 变量，并用截图对照设计稿（0.5 · active）
- [[ai-native-design-tools-c04]] Figma 与 Pencil 是分工不是替代——团队协作、精细视觉和设计系统维护留在 Figma，AI 快速出原型和"设计到代码"交给 Pencil，Claude Code 同时连两边的 MCP 做设计资产的双向流转（0.5 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[model-context-protocol]]：[[ai-native-design-tools-c01]]、[[ai-native-design-tools-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/revalidate——"Excalidraw 与 Draw.io 互补"降级 0.6 → 0.4（现行配图做法已变）。
- 2026-11-24：/extract-knowledge 厚度补抽 Pencil 上手指南：新增"画布设计闭环与设计到代码原则""Figma 与 Pencil 分工"两条；其余是操作语法速查，属手册内容不抽。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、待定 1

## 关联概念

- [[ai-native-pipeline]] — `part-of` 设计工具是 AI-Native Pipeline 的第一层
- [[model-context-protocol]] — `uses` 设计工具经 MCP 让 AI 读写画布、主导设计

## 来源日记

- [[Pencil设计工具上手指南]] — Pencil 实践
- [[在Obsidian中绘制Azure架构图]] — 绘图工具对比
