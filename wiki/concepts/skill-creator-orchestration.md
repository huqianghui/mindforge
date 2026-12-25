---
title: "Skill Creator & Orchestration"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - skill
  - orchestration
  - claude-code
aliases:
  - "Skill Creator"
  - "智能编排层"
related:
  - "[[skill-runtime]]"
  - "[[claude-code-extension-system]]"
  - "[[presentation-preparation]]"
---

# Skill Creator & Orchestration

## 摘要

融合多个 Skill 的正确架构是"编排层而非合并层"——不复制子 skill 代码，而是作为智能编排层通过 Decision Framework 做路由。Skill 跨平台兼容性是事实标准，同一份 SKILL.md 可在 Claude Code、Chat API、OpenAI Codex、Gemini CLI 等多个 AI Agent 中使用。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[skill-creator-orchestration-c01]] 融合 Skill 的正确架构是编排层而非合并层（可用 · active）
- [[skill-creator-orchestration-c02]] Explore Agent 自动分析比人手动对比更全面（待验证 · active）
- [[skill-creator-orchestration-c03]] Skill 跨平台兼容性是事实标准（可用 · active）
- [[skill-creator-orchestration-c04]] PPT 生成 skill 从单一编排层演进成按规模调度的 sub-agent 架构——小于 5 页编排器自己做完，5~10 页把逐页构建和评审修复交给 sub-agent，10 页以上编排器只做协调、构建并行；风格先锁进一份契约，评审独立且最多两轮（待验证 · active）
- [[skill-creator-orchestration-c05]] 多格式产出时，中间格式按每一页的内容选，不强行匹配最终格式，再由合并步骤统一；所有中间产物写到磁盘，组装前可以随时检查和改（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽第二批：用 Skill-Creator 打造 CSA 演示工具 +2（按规模调度的 sub-agent 架构、按页选中间格式与可检查的中间产物）。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 3

## 关联概念

- [[skill-runtime]] — `part-of` Skill Runtime 的编排层：多 Skill 的决策与路由

## 来源日记

- [[用Skill-Creator打造CSA演示工具|使用Skill-Creator融合多个PPT Skill]] — Skill 融合实践
- [[Claude-Code系列06：Plugin生态与开发]] — 跨平台兼容性

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 skill-creator-orchestration `part-of` skill-runtime；去掉关系 skill-creator-orchestration `extends` skill-runtime；去掉关系 skill-creator-orchestration `part-of` claude-code-extension-system｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 1ce47216
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜去掉关系 skill-creator-orchestration `contrasts` presentation-preparation｜—｜退役关系 [[skill-creator-orchestration]] `contrasts` [[presentation-preparation]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 fb2046fe
