---
title: "按知识加工、索引、查询、生成四个环节定位，Agentic RAG 只改查询，GraphRAG 与 PIKE-RAG 都重做知识加工但写进去的不同——写进去什么决定能回答什么，所以三者叠加：离线把知识侧产物写成检索字段，在线按问题类型路由"
id: rag-architecture-comparison-c12
tags:
  - wiki
  - claim
---

### Claim: 按知识加工、索引、查询、生成四个环节定位，Agentic RAG 只改查询，GraphRAG 与 PIKE-RAG 都重做知识加工但写进去的不同——写进去什么决定能回答什么，所以三者叠加：离线把知识侧产物写成检索字段，在线按问题类型路由
- **ID**：rag-architecture-comparison-c12
- **关于**：[[rag-architecture-comparison]]、[[agentic-rag]]、[[graphrag]]、[[pike-rag]]
- **关于关系**：[[agentic-rag]] `is-a` [[rag-architecture-comparison]]；[[graphrag]] `is-a` [[rag-architecture-comparison]]；[[pike-rag]] `is-a` [[rag-architecture-comparison]]
- **来源**：[[RAG系列02：三种方案各改了哪一环]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-15
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-08｜支持｜[[RAG系列02：三种方案各改了哪一环]]
- **漂移复核**：2026-12-15 确认——来源文章 12-14 只加了 OG-RAG 一节、对照表一列和叠加段一句（规则型文档按审定的字段模板抽成事实记录），本条内容不受影响
- **限定**：[[rag-architecture-comparison-c05]] — 写进去什么决定能回答什么，检索上限不只取决于让不让模型自己决定搜什么（对方已据此收窄，原为冲突 #11）

> 四种方案对照：基础 RAG 写等长切块 + 向量，擅长 L1、答案短；Agentic RAG（AI Search）写切块 + 混合索引，擅长 L1 + 多条件 L2；GraphRAG 写实体、关系、社区层级与报告，擅长整体总结与实体关联，答案长而综述式，更新要重算受影响社区；PIKE-RAG 写结构化分块、标签、原子问题，擅长多跳精确答案与术语专业，按分块局部重跑。推荐组合：离线用 PIKE 的手段生产出处路径、术语标签、原子问题字段写进现有 AI Search 索引，托管 agentic retrieval 不用改就能命中；在线事实型与多条件问题走 agentic retrieval，多跳依赖走 PIKE 迭代分解，全局型路由给 GraphRAG。共同的未决问题：GraphRAG 与 PIKE-RAG 写进知识库的东西都是 LLM 生成、没人担保，见 [[enterprise-ontology]] 里"让错有定义"一条。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 25a4f2a9
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 agentic-rag `part-of` rag-architecture-…→agentic-rag `is-a` rag-architecture-com…｜不变｜关系类型按用户裁决改写：agentic-rag part-of rag-architecture-comparison、graphrag part-of rag-architecture-comparison、pike-rag part-of rag-architecture-comparison｜校验 e204b83c
