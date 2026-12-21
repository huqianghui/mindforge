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
  - "[[personal-knowledge-compiler-workflow]]"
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
- **受影响的方法**：[[personal-knowledge-compiler-workflow]] 完全基于此决策

## 验证状态

- **验证方式**：对比 Wiki 方式和纯 RAG 方式回答个人知识问题的质量和效率
- **当前状态**：部分验证（55+ 概念 + 12 方法 + 237+ Claims 已建立）
- **验证证据**：知识提取和差距分析功能已运行，初步验证了"知识编译"的可行性。2026-04-23 进一步验证：原计划将 LLM Wiki 与 RAG 合并为 Azure 企业级方案（AI Search + CosmosDB Gremlin），实际使用后发现两者是不同范式——编译式知识（Wiki）与检索式知识（RAG）不适合强行合并。

## Claims

### Claim: 日记存在写入与消费的结构错配
- **ID**：wiki-over-rag-for-personal-knowledge-c01
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 LLM Wiki/RAG（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 日记按时间线写但按主题消费，线性增长没有网络效应。

### Claim: LLM Wiki 模型——LLM 是维护者不是问答者
- **ID**：wiki-over-rag-for-personal-knowledge-c02
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 LLM Wiki/RAG（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> "RAG = search, LLM Wiki = writing a book"。

### Claim: LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并
- **ID**：wiki-over-rag-for-personal-knowledge-c03
- **来源**：[[2026-04-23-周四]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 LLM Wiki/RAG（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 原计划将 LLM Wiki 与 RAG 合并为 Azure 企业级方案（Azure AI Search + CosmosDB Gremlin + OmniRAG 路由），实际使用 LLM Wiki 后发现两者本质不同：Wiki 是"编译一次持续维护"（writing a book），RAG 是"每次查询重新检索"（search）。强行合并增加复杂度但未增加核心价值。该方案已取消。

### Claim: 独立基准划清了图与向量各自的胜负域——图赢 multi-hop/时间推理/跨语料，简单查找不赢，混合永远赢过纯图
- **ID**：wiki-over-rag-for-personal-knowledge-c04
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-08-16
- **置信度**：0.8
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：“图赢 multi-hop/时间推理/跨语料，混合永远赢过纯图”依赖具体基准，本轮未检索原论文，无法下结论

> 独立评测数字（GraphRAG-Bench arXiv 2506.05690 等）：图赢的三样——multi-hop 推理 53.4% vs 42.9%、时间推理（Mem0 图变体 58.1 vs OpenAI memory 21.7，全领域最悬殊）、跨语料综合 64.4% vs 51.3%；图不赢的——简单事实查找纯向量 60.9% vs 最好的图方法 60.1%，图只添冗余上下文，且成本端 Microsoft GraphRAG 全局查询烧 331,375 token/query 对向量 RAG 的 880（HippoRAG 2 做到 1,008 证明高效可能）。实践共识：**按问题类型路由——查找用向量、因果链用图，混合永远赢过纯图**（HippoRAG 2 是标杆：赢 multi-hop 同时简单问题不退化）。一句话："向量检索找到听起来像你问题的东西，图找到与你答案相连的东西"——因为决策类知识活在结构里（决策记录、它取代的东西、触发它的事故，三条各自与问题不相似）。这为本决策"LLM Wiki 为主 + qmd 为辅"补上独立基准支撑：qmd（向量+BM25）管查找、wiki typed edges 管因果链，恰是路由共识的个人版。两个评测警示：LightRAG 自家基准大胜、独立评测崩到 6.6 F1（对照 HippoRAG 2 的 59.8）——永远不要相信只被作者自己评测过的系统；Mem0 自家论文里图变体在 multi-hop 反输非图变体——图是工具不是信仰。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、待定 1

## 关联概念

- [[llm-wiki]] — `grounds` 理论基础
- [[personal-knowledge-compiler]] — `implements` 实践框架
- [[rag-architecture-comparison]] — `contrasts` 架构对比分析

## 关联方法

- [[personal-knowledge-compiler-workflow]] — `produces` 基于此决策的工作流

## 来源

- [[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]] — PKC 实践
- [[2026-04-23-周四]] — 取消 RAG+Wiki 合并方案，确认两者是不同范式
- [[Graph-Engineering的三重含义]] — 图 vs 向量胜负域独立基准、按问题类型路由共识、LightRAG/Mem0 评测警示
