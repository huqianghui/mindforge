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
- [[llm-wiki-c02]] OmniRAG 是 RAG 侧的一种混合检索路由思路，不与 LLM Wiki 绑定（待验证 · active）
- [[llm-wiki-c03]] 在个人长期积累、知识以概念与关联为主的场景下，LLM Wiki 把编译结果和好的回答写回库里，知识随时间累积（复利）；传统 RAG 每次从原始碎片重新检索，不留积累（待验证 · active）
- [[llm-wiki-c04]] 个人知识编译实践的核心流程是 Obsidian 日记 → OMC 编排 → Wiki 概念页（待验证 · active）
- [[llm-wiki-c05]] LLM Wiki 模型——"RAG = search, LLM Wiki = writing a book"（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[personal-knowledge-compiler-c02]] LLM Wiki 模型——LLM 是维护者不是问答者（可用 · active）
- [[rag-architecture-comparison-c04]] Azure 企业级 LLM Wiki 架构——AI Search 做语义检索、图这一层改用 Fabric 里的 Graph、OmniRAG 路由（待验证 · outdated）
- [[wiki-over-rag-for-personal-knowledge-c03]] LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并（待验证 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[rag-architecture-comparison]]：[[llm-wiki-c03]]、[[llm-wiki-c05]]
- 本页 `grounds` [[wiki-over-rag-for-personal-knowledge]]：[[personal-knowledge-compiler-c02]]、[[wiki-over-rag-for-personal-knowledge-c03]]
- [[personal-knowledge-compiler]] `implements` 本页：[[personal-knowledge-compiler-c02]]
- [[rag-architecture-comparison]] `contrasts` 本页：[[llm-wiki-c03]]、[[llm-wiki-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

初始设计中 CosmosDB 被定位为 NoSQL 文档存储 + 向量索引，后经讨论修正为 Gremlin 图数据库角色，AI Search 承担搜索主体。这是一个架构认知的演进过程。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2、确认 1

## 关联概念

- [[rag-architecture-comparison]] — `contrasts` LLM Wiki 是"编译式"知识，RAG 是"检索式"知识
- [[loop-engineering]] — `constrains` "什么值得进入 wiki 永远是人的判断"是外循环的硬闸门（候选）
- [[wiki-over-rag-for-personal-knowledge]] — `grounds` 这个决策的理论基础

## 来源日记

- [[2026-04-12-周日]] — RAG 与 LLM Wiki 的 Azure 企业级方案设计
- [[2026-04-13-周一]] — Obsidian × OMC × LLM Wiki 实践文章完成；Knowledge Layer 重构

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 llm-wiki `grounds` wiki-over-rag-for-personal-knowledge｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 75bdffb7
- 2026-12-25 13:29｜人工（/edge-claims 确认）｜新增关系 llm-wiki `is-a` rag-architecture-comparison｜—｜新增关系 [[llm-wiki]] `is-a` [[rag-architecture-comparison]]：rag-architecture-comparison-c04 把 LLM Wiki 当对比里的一种架构；contrasts 边保留（llm-wiki-c03/c05 支撑）｜校验 da9af22b
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 llm-wiki `constrains` loop-engineering｜—｜改为候选 [[llm-wiki]] `constrains` [[loop-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0d069348
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 llm-wiki `uses` azure-copilot-ecosystem｜—｜退役关系 [[llm-wiki]] `uses` [[azure-copilot-ecosystem]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 fcf30582
- 2026-12-28 10:05｜人工（用户裁决，Claude Code 执行）｜去掉关系 llm-wiki `is-a` rag-architecture-comparison｜—｜冲突 #12 裁决（2026-12-28）：LLM Wiki 与 RAG 不适合合并，只保留 contrasts；is-a 的依据 rag-architecture-comparison-c04 已 outdated｜校验 5d605dc6
