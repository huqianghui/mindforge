---
title: "LLM Wiki"
created: "2026-04-12"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - llm
  - knowledge-management
  - rag
aliases:
  - "LLM Wiki"
  - "Personal Knowledge Compiler"
  - "PKC"
related:
  - "[[azure-copilot-ecosystem]]"
  - "[[loop-engineering]]"
  - "[[rag-architecture-comparison]]"
---

# LLM Wiki

## 摘要

LLM Wiki 是 Karpathy 提出的知识管理范式：用 LLM 将原始资料"编译"为结构化的 wiki 文章，知识"compiled once and kept current, not re-derived on every query"。与传统 RAG 的根本区别在于：RAG 在每次查询时从原始文档重新检索碎片 chunk，而 LLM Wiki 预先编译好结构化知识，形成可自增长的知识复利循环。

在个人实践中，LLM Wiki 演化为 Personal Knowledge Compiler（PKC）——以 Obsidian 日记为输入，通过 Claude Code + OMC 编排，将散落在日记中的经验提炼为持久化的 wiki 概念页。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[llm-wiki-c01]] Azure 企业级 LLM Wiki 的一种候选架构：AI Search 为主 + CosmosDB Gremlin 补图（0.4 · active）
- [[llm-wiki-c02]] OmniRAG 路由根据查询类型自动选择最优检索路径（0.45 · active）
- [[llm-wiki-c03]] LLM Wiki 的知识复利效应优于传统 RAG（0.6 · active）
- [[llm-wiki-c04]] 个人知识编译实践的核心流程是 Obsidian 日记 → OMC 编排 → Wiki 概念页（0.7 · active）
- [[llm-wiki-c05]] LLM Wiki 模型——"RAG = search, LLM Wiki = writing a book"（0.7 · active）

**也关于本页的 Claim**（主页面在别处）

- [[personal-knowledge-compiler-c02]] LLM Wiki 模型——LLM 是维护者不是问答者（0.7 · active）
- [[personal-knowledge-compiler-workflow-c02]] LLM Wiki 模型——LLM 是维护者不是问答者（0.7 · active）
- [[rag-architecture-comparison-c04]] Azure 企业级 LLM Wiki 架构——AI Search + CosmosDB Gremlin + OmniRAG 路由（0.4 · active）
- [[wiki-over-rag-for-personal-knowledge-c02]] LLM Wiki 模型——LLM 是维护者不是问答者（0.7 · active）
- [[wiki-over-rag-for-personal-knowledge-c03]] LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并（0.7 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[rag-architecture-comparison]]：[[llm-wiki-c03]]、[[llm-wiki-c05]]
- [[personal-knowledge-compiler]] `implements` 本页：[[personal-knowledge-compiler-c02]]
- [[personal-knowledge-compiler-workflow]] `grounds` 本页：[[personal-knowledge-compiler-workflow-c02]]
- [[rag-architecture-comparison]] `contrasts` 本页：[[llm-wiki-c03]]、[[llm-wiki-c05]]
- [[wiki-over-rag-for-personal-knowledge]] `grounds` 本页：[[wiki-over-rag-for-personal-knowledge-c02]]、[[wiki-over-rag-for-personal-knowledge-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

初始设计中 CosmosDB 被定位为 NoSQL 文档存储 + 向量索引，后经讨论修正为 Gremlin 图数据库角色，AI Search 承担搜索主体。这是一个架构认知的演进过程。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2、确认 1

## 关联概念

- [[azure-copilot-ecosystem]] — `uses` Azure 企业级实现的基础设施层
- [[rag-architecture-comparison]] — `contrasts` LLM Wiki 是"编译式"知识，RAG 是"检索式"知识
- [[loop-engineering]] — `constrains` "什么值得进入 wiki 永远是人的判断"是外循环的硬闸门

## 来源日记

- [[2026-04-12-周日]] — RAG 与 LLM Wiki 的 Azure 企业级方案设计
- [[2026-04-13-周一]] — Obsidian × OMC × LLM Wiki 实践文章完成；Knowledge Layer 重构
