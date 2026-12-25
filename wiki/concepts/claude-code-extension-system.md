---
title: "Claude Code Extension System"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - claude-code
  - plugin
  - skill
  - command
aliases:
  - "Claude Code 扩展体系"
  - "Command / Skill / Agent / Plugin"
related:
  - "[[skill-runtime]]"
---

# Claude Code Extension System

## 摘要

Claude Code 的扩展体系经历三次演进：Command（固定 prompt 模板，共享主 session context）→ Skill（知识注入，被动触发，AI 自动判断加载）→ Plugin（命名空间隔离 + Marketplace 分发）。Plugin 是分发单元不是运行时单元——安装后被"拆包"，运行时 model 看到的是独立的 tool/skill/command。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[claude-code-extension-system-c01]] 自定义 Command 已并入 Skill——扩展体系是 Skill 加 Agent，Plugin 负责打包分发（可用 · active）
- [[claude-code-extension-system-c02]] Plugin 是 Coding Agent 从"工具"走向"平台"的关键拐点（可用 · active）
- [[claude-code-extension-system-c03]] Plugin 是分发单元不是运行时单元（可用 · active）
- [[claude-code-extension-system-c04]] 扩展机制经历三次演进（可用 · active）
- [[claude-code-extension-system-c05]] 入口和执行分开：Command（现为 Skill）做入口，Agent 做隔离执行——把长规范塞进入口会占满主会话上下文、不能限工具、也不能被别处复用（待验证 · active）
- [[claude-code-extension-system-c06]] 不是每个角色都需要独立的 agent 定义——prompt 每次动态生成的角色用通用 agent 加模板，prompt 固定的角色才写成专用 agent 文件（待验证 · active）

**说明本页关联的 Claim**

- [[skill-pattern]] `part-of` 本页：[[claude-code-extension-system-c01]]、[[claude-code-extension-system-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽 Claude Code 系列 04：新增"入口与执行分开"和"不是每个角色都要独立 agent 定义"两条。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2

## 关联概念

- [[skill-runtime]] — `uses` Skill 的运行时执行模型

## 来源日记

- [[Claude-Code系列04：Command、Skill与Agent]] — Command/Skill/Agent 三层解析
- [[Claude-Code系列06：Plugin生态与开发]] — Plugin 生态与演进

## 修改记录

- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[claude-code-extension-system]] `uses` [[skill-runtime]]｜—｜批准关系 [[claude-code-extension-system]] `uses` [[skill-runtime]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8f5606ee
