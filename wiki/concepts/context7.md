---
title: "Context7"
created: "2026-04-13"
updated: "2026-11-16"
tags:
  - wiki
  - concept
  - mcp
  - documentation
  - context
aliases:
  - "Context7"
related:
  - "[[model-context-protocol]]"
  - "[[agent-search-tools]]"
---

# Context7

## 摘要

Context7 是一个实时文档 MCP Server，解决 LLM 因训练数据截止日期而使用过时 API 参数的问题。架构极简——仅暴露 2 个工具（resolve-library-id 和 query-docs），检索和排序在服务端完成，不消耗 LLM 推理 tokens。支持数千个开源库文档和版本特定查询。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[context7-c01]] Context7 解决 LLM 使用过时 API 的问题（0.8 · active）
- [[context7-c02]] 架构极简——仅 2 个工具（0.7 · active）
- [[context7-c03]] 支持版本特定查询和数千库文档（0.7 · active）
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2

## 关联概念

- [[model-context-protocol]] — `implements` MCP 本身的定义与 runtime 落点
- [[agent-search-tools]] — `part-of` Context7 是 Agent 搜索三剑客之一

## 来源日记

- [[Context7：实时获取最新文档的MCP-Server]] — Context7 使用实践
