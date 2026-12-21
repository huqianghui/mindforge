---
title: "LazyGraphRAG 把理解全部推迟到查询时——索引只用 NLP 抽名词短语、按共现连边并划分社区，不调用 LLM；索引成本与向量 RAG 相同，是完整 GraphRAG 的 0.1%"
id: graphrag-c04
tags:
  - wiki
  - claim
---

### Claim: LazyGraphRAG 把理解全部推迟到查询时——索引只用 NLP 抽名词短语、按共现连边并划分社区，不调用 LLM；索引成本与向量 RAG 相同，是完整 GraphRAG 的 0.1%
- **ID**：graphrag-c04
- **关于**：[[graphrag]]
- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：Microsoft Research 博客 https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/ ："LazyGraphRAG data indexing costs are identical to vector RAG and 0.1% of the costs of full GraphRAG"；相关性测试预算 500、用更强模型时查询成本为 GraphRAG 全局搜索 C2 的 4%。数字为厂商博客自述，非同行评审

> 查询时先让 LLM 把问题拆成三到五个子问题，按向量相似度给文本块和社区排序，再让便宜的模型逐句判断相关性，必要时深入子社区，直到用完"相关性测试预算"；预算越大质量越高、成本越高。它连实体和关系类型都没有，只有名词短语和"一起出现过"。Microsoft Discovery 的知识库索引就建在 LazyGraphRAG 上。按"理解发生在什么时候"排成光谱：LazyGraphRAG 在查询时理解，GraphRAG 在索引时让模型自己理解，本体先行在索引前由专家定结构、索引时让模型按结构填。
