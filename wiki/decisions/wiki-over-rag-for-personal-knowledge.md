---
title: "LLM Wiki 优于 RAG：个人知识管理架构"
created: "2026-04-13"
updated: "2026-11-07"
tags:
  - wiki
  - decision
  - knowledge-management
  - rag
decision_status: "active"
related_concepts:
  - "[[llm-wiki]]"
  - "[[personal-knowledge-compiler]]"
  - "[[rag-architecture-comparison]]"
related_methods:
---

# LLM Wiki 优于 RAG：个人知识管理架构

## 背景

个人知识管理面临日记"写后即沉"的问题。需要选择知识组织和检索架构：传统 RAG（检索增强生成）还是 LLM Wiki（知识预编译）？

## 选项分析

### 选项 A: RAG（检索增强生成）

- **优势**：无需预处理；实时检索最新内容；成熟技术栈
- **劣势**：每次查询重新派生知识（"search"）；不产生知识网络效应；碎片化检索无法呈现概念全貌
- **适用条件**：大规模非结构化文档库；需要精确引用原文时

### 选项 B: LLM Wiki（知识预编译）

- **优势**：知识编译一次持续维护（"writing a book"）；产生概念间网络效应；Claims 有置信度和生命周期；知识随时间复利增长
- **劣势**：需要持续维护（提取、演进、冲突检测）；初始建设成本高
- **适用条件**：长期个人知识积累；需要概念间关联和演进追踪

### 选项 C: 混合方案（Wiki + RAG）

- **优势**：Wiki 做结构化知识，RAG 做细节检索
- **劣势**：维护两套系统；需要路由机制（OmniRAG）
- **适用条件**：企业级场景；个人知识库规模足够大时

## 决策结论

- **选择**：LLM Wiki 为主，qmd 本地搜索为辅
- **理由**：个人知识管理的核心价值在于知识的结构化和关联，不在于检索速度。"RAG = search, LLM Wiki = writing a book"——Karpathy 模型
- **放弃理由**：纯 RAG 不产生知识网络效应，每次查询从头派生相当于"每次都重新学一遍"
- **前提假设**：知识库规模在数百概念级别，LLM 维护成本可接受——如果规模增长到数千概念需重新评估

## 影响范围

- **受影响的概念**：[[llm-wiki]]、[[personal-knowledge-compiler]]
- **受影响的方法**：[[personal-knowledge-compiler]] 完全基于此决策

## 验证状态

- **验证方式**：对比 Wiki 方式和纯 RAG 方式回答个人知识问题的质量和效率
- **当前状态**：部分验证（55+ 概念 + 12 方法 + 237+ Claims 已建立）
- **验证证据**：知识提取和差距分析功能已运行，初步验证了"知识编译"的可行性。2026-04-23 进一步验证：原计划将 LLM Wiki 与 RAG 合并为 Azure 企业级方案（AI Search + CosmosDB Gremlin），实际使用后发现两者是不同范式——编译式知识（Wiki）与检索式知识（RAG）不适合强行合并。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[wiki-over-rag-for-personal-knowledge-c03]] LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并（待验证 · active）
- [[wiki-over-rag-for-personal-knowledge-c04]] 基准里图在复杂推理和上下文摘要上占优、简单事实查找没有明显优势；"混合永远更好"与"时间推理图占优"未获论文支持（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[personal-knowledge-compiler-c01]] 日记存在写入与消费的结构错配（待验证 · active）
- [[personal-knowledge-compiler-c02]] LLM Wiki 模型——LLM 是维护者不是问答者（可用 · active）

**说明本页关联的 Claim**

- [[llm-wiki]] `grounds` 本页：[[personal-knowledge-compiler-c02]]、[[wiki-over-rag-for-personal-knowledge-c03]]
- [[rag-architecture-comparison]] `contrasts` 本页：[[wiki-over-rag-for-personal-knowledge-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：降级 1（c04）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、待定 1

## 关联概念


## 关联方法

- [[personal-knowledge-compiler]] — `produces` 基于此决策的工作流

## 来源

- [[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]] — PKC 实践
- [[2026-04-23-周四]] — 取消 RAG+Wiki 合并方案，确认两者是不同范式
- [[Graph-Engineering的三重含义]] — 图 vs 向量胜负域独立基准、按问题类型路由共识、LightRAG/Mem0 评测警示

## 修改记录

- 2026-12-23 14:53｜人工（用户裁决，Claude Code 执行）｜新增关系 wiki-over-rag-for-personal-knowledge `produces` personal-knowledge-compiler；去掉关系 wiki-over-rag-for-personal-knowledge `produces` personal-knowledge-compiler-workflow｜—｜同义词合并：personal-knowledge-compiler-workflow 是 04-13 引入方法类时照着复制出的同一件事，并入 personal-knowledge-compiler；它的 grounds llm-wiki 方向写反，已由 PKC implements llm-wiki 表达，不迁入｜校验 4afbdb88
- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 wiki-over-rag-for-personal-knowledge `grounds` llm-wiki；去掉关系 wiki-over-rag-for-personal-knowledge `implements` personal-knowledge-compiler｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 7ae02d6f
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 wiki-over-rag-for-personal-knowledge `contrasts` rag-architecture-comparison｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 125f0b9e
