---
title: "Agent Search Tools"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - search
  - exa
  - tavily
  - context7
aliases:
  - "AI Agent 搜索三剑客"
  - "Exa / Tavily / Context7"
related:
  - "[[context-engineering]]"
---

# Agent Search Tools

## 摘要

Exa、Tavily 和 Context7 是 AI Agent 的三大搜索工具，覆盖不同搜索需求象限：Exa 用于深度语义研究，Tavily 用于实时事实搜索，Context7 用于版本特定技术文档。传统搜索引擎返回"链接列表"不适合 Agent 消费，Agent 需要结构化、可直接消费的内容。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-search-tools-c01]] Exa 与 Tavily 功能大量重叠，Context7 专注版本化技术文档（可用 · active）
- [[agent-search-tools-c02]] Agent 需要结构化内容而非链接列表（待验证 · active）
- [[agent-search-tools-c03]] Exa MCP Server 只是协议适配器（可用 · active）
- [[agent-search-tools-c04]] agent 的外部工具栈可以分四层——检索层找最相关的信息、访问层去具体平台拿原始数据、描述层让 agent 知道工具怎么用、执行层跑命令；按"要什么"选层，而不是在 MCP 与 CLI 之间二选一（待验证 · active）

**说明本页关联的 Claim**

- [[context7]] `is-a` 本页：[[agent-search-tools-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/revalidate——"Exa MCP 只是协议适配器"确认 0.7 → 0.8；"三大工具互补"降级 0.8 → 0.65（Exa 与 Tavily 功能重叠扩大）。
- 2026-11-24：/extract-knowledge 厚度补抽第二批：Agent-Reach 与 OpenCLI +1（工具栈四层与选择框架）。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 2、长效 1

## 关联概念


## 来源日记

- [[Agent搜索三剑客：Exa、Tavily与Context7]] — 搜索工具对比与配置
- [[Agent-Reach与OpenCLI]] — 检索、访问、描述、执行四层工具栈

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-search-tools `part-of` context-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 da39a3ee
