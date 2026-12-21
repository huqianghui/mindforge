---
title: "Agentic RAG"
created: "2026-12-09"
updated: "2026-12-15"
tags:
  - wiki
  - concept
  - agentic-rag
  - rag
  - azure-ai-search
aliases:
  - "智能体检索增强"
  - "Agentic Retrieval"
  - "AgenticRAG"
related:
  - "[[rag-architecture-comparison]]"
  - "[[pike-rag]]"
  - "[[graphrag]]"
  - "[[rag-staged-rollout]]"
  - "[[oa-rag]]"
---

# Agentic RAG（智能体检索增强）

## 摘要

Agentic RAG 在基础 RAG 的检索前后加了一个会看问题的 Agent：判断问题类型、改写或拆分查询、决定去哪个知识库，检索失败就换一条路再试。常见两种结构——Router（一个 Agent 做分类、改写和路由）和 Multi-Agent（规划、执行、合成三类 Agent，工具不限于知识库）。Azure AI Search 的 agentic retrieval 是它"查询规划 + 并行子查询 + 合并带引用返回"那一段的托管形态。

它在 RAG 四个环节里只改第 ③ 环（查询），知识库和基础 RAG 一样：查得更聪明，知识没变。所以切分、术语这类第 ① 环的失败，会在每条子查询里照样发生——这是它和 [[graphrag]]、[[pike-rag]] 能叠加的原因。AgenticRAG 论文（四工具迭代检索、消融与 Azure 产品对照）的三条 Claim 记在 [[rag-architecture-comparison]]。

## Claims

### Claim: Agentic RAG 有 Router 与 Multi-Agent 两种结构；Router 是让多种 RAG 共存最务实的方式，Multi-Agent 的代价是每问多次模型调用、延迟取最慢的一路，以及 Agent 以谁的身份访问业务系统、怎么观测
- **ID**：agentic-rag-c01
- **来源**：[[RAG系列01：基础RAG的三个前提]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论

> Router：判断问题类型、改写查询、决定去哪个知识库，检索失败就换路再试。Multi-Agent：规划、执行、合成三类 Agent，Web 搜索、协作工具、业务系统都可以当检索源。结构划分可参考 Weaviate 的 What Is Agentic RAG。身份与观测是 Multi-Agent 必须先解决的问题，和 agent 身份、出站治理同一类（见 [[agent-platform]]）。

### Claim: Agentic RAG 查得更聪明，知识没变——它只改查询环，每条子查询仍在"固定切块 + 向量"的索引上检索，条款被切断、业务说法对不上术语、表格丢表头这些失败会照样发生
- **ID**：agentic-rag-c02
- **来源**：[[RAG系列02：三种方案各改了哪一环]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-15
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论
- **漂移复核**：2026-12-15 确认——来源文章 12-14 只加了 OG-RAG 一节、对照表一列和叠加段一句（规则型文档按审定的字段模板抽成事实记录），本条内容不受影响

> Azure AI Search 的 agentic retrieval 拿到问题和对话历史后，由 LLM 规划几条子查询，并行跑混合检索和语义排序，再合并、去重、带引用返回，Router 与 Multi-Agent 里"查询规划、并行检索、结果合成"这一段都托管了。对多条件、彼此不依赖的问题（"同时满足 A 和 B 的产品"）已经够用。但"知识本身没进索引，查询侧改得再好也查不到"——要改的是第 ① 环，见 [[pike-rag]]。产品行为按 2026-12 文章描述，未逐项对照当前官方文档。

### Claim: 普通 agent 式多跳方法（Self-Ask、IRCoT、Iter-RetGen）的分解器不知道库里有什么，子问题常常落空；MuSiQue 上几种方法准确率在 49~56 之间，彼此接近
- **ID**：agentic-rag-c03
- **来源**：[[RAG系列04：PIKE-RAG把专业知识写进知识库]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.75
- **状态**：active
- **证据类型**：实验论文
- **复核**：2026-12-09 核对一致——依据：ICML 2025 KAR3 论文 Table 1（GPT-4，MuSiQue Acc）：IRCoT 49.20、Self-Ask w/ R. 51.40、Iter-RetGen 55.60，Naive RAG 44.40

> 分解、反思这些能力 agent 式方法都有，提出的子问题却是"库里可能没有"的，检索落空再分解再落空，每一跳还会撞上基础 RAG 的切分与术语失败。把分解和知识侧的原子问题库耦合起来的 KAR3 到 62.6（见 [[pike-rag]]）——增量来自知识侧，不来自更会分解。

## 冲突与演进

- 2026-12-15：漂移复核——"查得更聪明，知识没变"一条确认；OA-RAG 作为本页的变种建页 [[oa-rag]]（查询对象换成本体服务）。
- 2026-12-09：/extract-knowledge 建页。structural-gaps 第 1 节 `agentic-rag` 名词缺口（RAG 系列 01~03 打 tag，04 与论文精读 AgenticRAG 也正面讨论）。AgenticRAG 论文的三条 Claim 留在 [[rag-architecture-comparison]] 原处，不搬动。

## 关联概念

- [[rag-architecture-comparison]] — `part-of` RAG 架构里只改查询环的一支，与 GraphRAG、PIKE-RAG 叠加
- [[graphrag]] — `contrasts` 改查询 vs 改知识：GraphRAG 从第 ① 环重做，Agentic RAG 不碰知识
- [[agent-platform]] — `uses` Multi-Agent 结构里 Agent 以谁的身份访问业务系统、怎么观测，归平台层治理

## 关联方法

- [[rag-staged-rollout]] — `part-of` 演进路线第 2 步：多知识库路由、子查询并行；多条件问题占比低就不上

## 来源日记

- [[RAG系列01：基础RAG的三个前提]] — Router 与 Multi-Agent 两种结构与代价、路由比替换划算
- [[RAG系列02：三种方案各改了哪一环]] — AI Search agentic retrieval 是托管形态，知识没变
- [[RAG系列03：GraphRAG的适用边界]] — GraphRAG 作为 Agentic RAG 之下处理全局型问题的一个工具
- [[RAG系列04：PIKE-RAG把专业知识写进知识库]] — agent 式多跳方法的对照数字
- [[2026-05-28-AgenticRAG]] — 论文精读（Claim 在 [[rag-architecture-comparison]]）
- [[2026-12-08-周二]] — RAG 系列 01~05 成文
- [[2026-12-14-OA-RAG]] — 查询对象换成本体服务的变种（Claim 在 [[oa-rag]]）
