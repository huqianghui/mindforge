---
title: "Spec-Driven Development（SDD）"
created: "2026-07-21"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - methodology
  - ai-coding
aliases:
  - "SDD"
  - "规格驱动开发"
related:
  - "[[spec-driven-vs-methodology-framework]]"
  - "[[generation-evaluation-separation]]"
  - "[[harness-engineering]]"
  - "[[ai-skill-formation]]"
---

# Spec-Driven Development（SDD）

## 摘要

Spec-Driven Development（规格驱动开发）是 AI 时代的开发方法论：规格（Spec）成为第一等公民，代码是规格的实现产物——即"Power Inversion"（权力反转，代码服务于规格而非规格服务于代码）。SDD 通过模板约束 AI 生成、Constitution 固化项目原则（Test-First 不可协商）、并与 TDD/V-Model 融合形成"规格轨 + 验证轨"双轨演进。核心分工是"AI 起草，人类拍板，脚本验证，Git 记账"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[spec-driven-development-c01]] SDD 的核心是 Power Inversion——代码服务于规格（待验证 · active）
- [[spec-driven-development-c02]] 模板即约束——SDD 用七种模板手法把方法论编译进 AI 工作流（待验证 · active）
- [[spec-driven-development-c03]] Constitution 是项目级不可变原则，Test-First 不可协商（待验证 · active）
- [[spec-driven-development-c04]] V-Model 双轨——每层规格配对测试规格，用确定性脚本验证追溯（待验证 · active）
- [[spec-driven-development-c05]] SDD 的角色分工是"AI 起草，人类拍板，脚本验证，Git 记账"（待验证 · active）
- [[spec-driven-development-c06]] 行业采用呈三层模型（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[generation-evaluation-separation-c04]] SDD 的"AI 起草，人类拍板，脚本验证"是分离原则在合规/规格验证域的实例（待验证 · active）
- [[spec-kit-c01]] 十命令四阶段——SDD 方法论被编译成命令序列（可用 · active）

**说明本页关联的 Claim**

- 本页 `implements` [[generation-evaluation-separation]]：[[generation-evaluation-separation-c04]]
- [[spec-kit]] `implements` 本页：[[spec-kit-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 6

## 关联概念

- [[generation-evaluation-separation]] — `implements` "AI 起草，人类拍板"的分工是生成-评估分离原则在规格/合规域的具体实施
- [[harness-engineering]] — `implements` "确定性脚本验证、不交给 LLM"是 Harness 工程原则在方法论层的具体实施

## 来源日记

- [[Spec-Kit系列00：SDD、TDD与V-Model融合]] — SDD/TDD/V-Model 融合方法论（2026-07-20）
- [[Spec-Kit系列01：整体认识]] — SDD 在 spec-kit 中的工程落地（2026-07-20）

## 修改记录

- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[spec-driven-development]] `implements` [[harness-engineering]]｜—｜批准关系 [[spec-driven-development]] `implements` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 5a80e5cf
