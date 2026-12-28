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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agentic-rag-c01]] Agentic RAG 有 Router 与 Multi-Agent 两种结构；Router 是让多种 RAG 共存最务实的方式，Multi-Agent 的代价是每问多次模型调用、延迟取最慢的一路，以及 Agent 以谁的身份访问业务系统、怎么观测（待验证 · active）
- [[agentic-rag-c02]] Agentic RAG 查得更聪明，知识没变——它只改查询环，每条子查询仍在"固定切块 + 向量"的索引上检索，条款被切断、业务说法对不上术语、表格丢表头这些失败会照样发生（待验证 · active）
- [[agentic-rag-c03]] 普通 agent 式多跳方法（Self-Ask、IRCoT、Iter-RetGen）的分解器不知道库里有什么，子问题常常落空；MuSiQue 上几种方法准确率在 49~56 之间，彼此接近（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[graphrag-c09]] 问题分三类，只有两类需要图——全局型（整体在讲什么、反复出现的模式，对应 Global）、关联型（某个实体和哪些有关，对应 Local / DRIFT）；精确事实型交给向量 RAG、Agentic RAG 或 PIKE-RAG（待验证 · active）
- [[rag-architecture-comparison-c05]] 知识加工不变时，查询这一环的效果取决于让不让模型自己决定"搜什么、读哪里、什么时候够"——AgenticRAG 用 Search / Find / Open / Summarize 四个工具迭代检索，BRIGHT 上 R@1 从单次检索的 8.41% 升到 49.6%，无需训练；条款被切断、术语对不上这类失败要靠改知识加工（可用 · active）
- [[rag-architecture-comparison-c07]] Azure AI Search 的 Agentic Retrieval 以查询规划与并行子查询为核心——文档内深读与中途压缩要自己补，有界多轮规划已在预览中出现（可用 · active）
- [[rag-architecture-comparison-c12]] 按知识加工、索引、查询、生成四个环节定位，Agentic RAG 只改查询，GraphRAG 与 PIKE-RAG 都重做知识加工但写进去的不同——写进去什么决定能回答什么，所以三者叠加：离线把知识侧产物写成检索字段，在线按问题类型路由（待验证 · active）

**说明本页关联的 Claim**

- 本页 `is-a` [[rag-architecture-comparison]]：[[rag-architecture-comparison-c05]]、[[rag-architecture-comparison-c12]]
- [[graphrag]] `contrasts` 本页：[[graphrag-c09]]
- [[pike-rag]] `extends` 本页：[[agentic-rag-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-15：漂移复核——"查得更聪明，知识没变"一条确认；OA-RAG 作为本页的变种建页 [[oa-rag]]（查询对象换成本体服务）。
- 2026-12-09：/extract-knowledge 建页。structural-gaps 第 1 节 `agentic-rag` 名词缺口（RAG 系列 01~03 打 tag，04 与论文精读 AgenticRAG 也正面讨论）。AgenticRAG 论文的三条 Claim 留在 [[rag-architecture-comparison]] 原处，不搬动。

## 关联概念

- [[rag-architecture-comparison]] — `is-a` 一种只改查询环的 RAG，与 GraphRAG、PIKE-RAG 叠加
- [[agent-platform]] — `uses` Multi-Agent 结构里 Agent 以谁的身份访问业务系统、怎么观测，归平台层治理（候选）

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

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 agentic-rag `is-a` rag-architecture-comparison；去掉关系 agentic-rag `part-of` rag-architecture-comparison｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 359a2b2a
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agentic-rag `part-of` rag-staged-rollout｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 359a2b2a
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agentic-rag `uses` agent-platform｜—｜改为候选 [[agentic-rag]] `uses` [[agent-platform]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 13dc68dc
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 agentic-rag `contrasts` graphrag｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 5d124b77
