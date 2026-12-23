---
title: "基础 RAG 隐含三个前提，各被一类问题打破——答案在一两段里（全局归纳问题 → GraphRAG）、问题和正文长得像（术语与字面精确 → Hybrid 与术语标签）、Top-K 拼起来就能答（噪声、条款切断、多条件 → 重排、结构切分、问题分解）"
id: rag-architecture-comparison-c10
tags:
  - wiki
  - claim
---

### Claim: 基础 RAG 隐含三个前提，各被一类问题打破——答案在一两段里（全局归纳问题 → GraphRAG）、问题和正文长得像（术语与字面精确 → Hybrid 与术语标签）、Top-K 拼起来就能答（噪声、条款切断、多条件 → 重排、结构切分、问题分解）
- **ID**：rag-architecture-comparison-c10
- **关于**：[[rag-architecture-comparison]]、[[graphrag]]
- **关于关系**：[[graphrag]] `is-a` [[rag-architecture-comparison]]
- **来源**：[[RAG系列01：基础RAG的三个前提]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-08｜支持｜[[RAG系列01：基础RAG的三个前提]]

> "过去两年所有质量事件报告里反复出现的根因"这类问题，答案在对全部报告的归纳里，Top-K 只会落在几份报告上——不是 embedding 不够好或 K 不够大，而是检索的单位不对。向量编码的是"像不像"，不是"是不是同一个东西"，型号、编号、条款号这类查询关键词检索一次命中、向量经常漏。七种常见架构（Retrieve-and-rerank、Hybrid、Multimodal、Graph、Agentic Router、Agentic Multi-Agent）都能对回到其中一个前提。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 649a10cb
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 graphrag `part-of` rag-architecture-com…→graphrag `is-a` rag-architecture-compar…｜不变｜关系类型按用户裁决改写：graphrag part-of rag-architecture-comparison｜校验 f14d8502
