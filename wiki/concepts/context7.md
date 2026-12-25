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
- [[context7-c01]] Context7 解决 LLM 使用过时 API 的问题（可用 · active）
- [[context7-c02]] Context7 的 MCP 仍只有 2 个工具，另有不走 MCP 的 CLI+Skills 模式（可用 · active）
- [[context7-c03]] 支持版本特定查询和数千库文档（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-search-tools-c01]] Exa 与 Tavily 功能大量重叠，Context7 专注版本化技术文档（可用 · active）

**说明本页关联的 Claim**

- 本页 `implements` [[model-context-protocol]]：[[context7-c02]]
- 本页 `is-a` [[agent-search-tools]]：[[agent-search-tools-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2

## 关联概念

- [[agent-search-tools]] — `is-a` 一种专查版本对应技术文档的 Agent 搜索工具（三剑客之一）
- [[model-context-protocol]] — `implements` Context7 以 MCP server 提供版本化技术文档，另有不走 MCP 的 CLI+Skills 模式

## 来源日记

- [[Context7：实时获取最新文档的MCP-Server]] — Context7 使用实践

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 context7 `is-a` agent-search-tools；去掉关系 context7 `part-of` agent-search-tools｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 83dbe841
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜新增关系 context7 `implements` model-context-protocol｜—｜新增关系 [[context7]] `implements` [[model-context-protocol]]：替代原反向边；由 context7-c02 支撑（2026-12-25 第三轮）｜校验 edd42ff8
