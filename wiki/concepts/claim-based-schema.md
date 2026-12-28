---
title: "基于论断的知识模式（Claim-Based Schema）"
created: "2026-04-17"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - knowledge-management
  - schema
  - personal-knowledge
aliases:
  - "基于论断的知识模式"
  - "Claim-Based Schema"
  - "Claim Schema"
related:
  - "[[personal-knowledge-compiler]]"
  - "[[llm-wiki]]"
  - "[[feedback-loop]]"
---

# 基于论断的知识模式（Claim-Based Schema）

## 摘要

Claim-Based Schema 是 Personal Knowledge Compiler 的核心数据模型——知识存成论断，事实也带着来源和条件存。每条 Claim 包含：论断内容、证据来源、置信度（0.0~1.0）和生命周期状态（active/conflicting/outdated/stale）。这种设计承认知识的不确定性和演进性，区别于传统的"是/否"知识存储。

设计哲学：知识不是固定的事实集合，而是带证据的论断的演化系统。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[claim-based-schema-c01]] "知识存论断，事实也带着来源和条件存"是知识系统的设计哲学（待验证 · active）
- [[claim-based-schema-c02]] Claim 生命周期驱动知识自动演进（待验证 · active）
- [[claim-based-schema-c03]] 置信度由证据数量和一致性决定（待验证 · outdated）
- [[claim-based-schema-c04]] 置信度由证据项计算——LLM 只记证据，脚本按规则算出待验证 / 可用 / 已验证三档，置信度由等级派生（已验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-13：PKC 系列 02 中首次完整定义 Claim-Based Schema 及其自动演进规则。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[personal-knowledge-compiler]] — `part-of` Claim-Based Schema 是 PKC 的核心数据模型
- [[llm-wiki]] — `implements` LLM Wiki 理念通过 Claim-Based Schema 落地
- [[feedback-loop]] — `uses` 实践反馈驱动 Claim 置信度更新

## 来源日记

- [[PKC系列02：个人知识编译器进化]] — Section 2.1 Claim-Based Schema 完整定义

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 claim-based-schema `part-of` personal-knowledge-compiler｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 1d680a09
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[claim-based-schema]] `implements` [[llm-wiki]]｜—｜批准关系 [[claim-based-schema]] `implements` [[llm-wiki]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1d680a09
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[claim-based-schema]] `uses` [[feedback-loop]]｜—｜批准关系 [[claim-based-schema]] `uses` [[feedback-loop]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1d680a09
