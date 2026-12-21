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

### Claim: Azure 企业级 LLM Wiki 的一种候选架构：AI Search 为主 + CosmosDB Gremlin 补图
- **ID**：llm-wiki-c01
- **来源**：[[2026-04-12-周日]]
- **首次出现**：2026-04-12
- **最近更新**：2026-11-07
- **置信度**：0.4
- **状态**：active
- **证据类型**：理论
- **复核**：2026-11-07 降级——依据：vault 内更新的决策页 wiki/decisions/wiki-over-rag-for-personal-knowledge.md（2026-04-23）写明：原计划合并为 AI Search + CosmosDB Gremlin 方案，实际使用后发现两者是不同范式；wiki/concepts/rag-architecture-comparison.md 仍保留该方案作企业级参考

> **现行结论（2026-11-07 降级）**：改为'仅作为企业级的一种候选架构，个人场景已被决策页否定'
>
> 以下为原记录：
> AI Search 承担文档/向量存储 + 混合检索（BM25 + Vector）+ 语义重排的搜索主体角色；CosmosDB Gremlin API 专注于 Entity + Relationship 的存储与多跳遍历——对应 Obsidian 的 Graph View / Backlinks / `[[wikilinks]]`。CosmosDB 不做文档/向量主存储。

### Claim: OmniRAG 路由根据查询类型自动选择最优检索路径
- **ID**：llm-wiki-c02
- **来源**：[[2026-04-12-周日]]
- **首次出现**：2026-04-12
- **最近更新**：2026-11-07
- **置信度**：0.45
- **状态**：active
- **证据类型**：理论
- **复核**：2026-11-07 降级——依据：同上：wiki/decisions/wiki-over-rag-for-personal-knowledge.md 第 93 行说明合并方案已不采用；OmniRAG 路由仅是 RAG 内部概念

> **现行结论（2026-11-07 降级）**：限定为'RAG 侧的混合检索路由思路'，不再与 LLM Wiki 绑定
>
> 以下为原记录：
> 语义/关键词查询走 AI Search（主路径），关系/遍历查询走 CosmosDB Gremlin（补充路径），复合查询先 Gremlin 图遍历缩小范围再 AI Search 精排。比单一 Vector RAG 能回答更广泛的问题。

### Claim: LLM Wiki 的知识复利效应优于传统 RAG
- **ID**：llm-wiki-c03
- **来源**：[[2026-04-12-周日]]、[[2026-04-13-周一]]
- **首次出现**：2026-04-12
- **最近更新**：2026-04-15
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 'wiki compounds'、知识复利：wiki/concepts/llm-wiki.md，Notes/AI/AI-coporation/与AI相处之道：从工具到认知伙伴.md 同向）；注：'优于'为定性判断，无对照实验

> 传统 RAG 的 chunk 质量依赖分块策略，每次查询从原始文档重新检索碎片。LLM Wiki 的文章由 LLM 编译保证质量（已综合、交叉引用），好的回答可写回 wiki 形成自增长循环——Karpathy 所说的 "the wiki compounds over time"。

### Claim: 个人知识编译实践的核心流程是 Obsidian 日记 → OMC 编排 → Wiki 概念页
- **ID**：llm-wiki-c04
- **来源**：[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：库内无矛盾（wiki/concepts/personal-knowledge-compiler.md 与 PKC 系列同向）；流程描述为作者自身实践，仍与当前 inbox/loop 流程兼容

> 已完成文章 → 从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践。核心理念：Vault 是 Source of Truth，OMC 是编排调度层（维护者），不是记忆本身。知识以 Concept + Claims 形式结构化。

### Claim: LLM Wiki 模型——"RAG = search, LLM Wiki = writing a book"
- **ID**：llm-wiki-c05
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 'RAG = search'：wiki/concepts/llm-wiki.md、wiki/decisions/wiki-over-rag-for-personal-knowledge.md）

> Karpathy 的 LLM Wiki 模型将 LLM 视为知识维护者（像 Wikipedia 编辑）而非问答者。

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
