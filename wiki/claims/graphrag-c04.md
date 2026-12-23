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
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-06｜支持｜[microsoft.com/en-us/research/blog/lazygraphrag-set](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)｜Microsoft Research 官方博客
  - 推断｜2026-12-03｜支持｜[[GraphRAG系列02：LazyGraphRAG与本体先行]]
  - 官方文档｜2026-12-06｜支持｜[LazyGraphRAG: Setting a new standard for quality and cost](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)
- **复核**：2026-12-06 确认——依据：Microsoft Research 博客 https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/ ："LazyGraphRAG data indexing costs are identical to vector RAG and 0.1% of the costs of full GraphRAG"；相关性测试预算 500、用更强模型时查询成本为 GraphRAG 全局搜索 C2 的 4%。数字为厂商博客自述，非同行评审

> 查询时先让 LLM 把问题拆成三到五个子问题，按向量相似度给文本块和社区排序，再让便宜的模型逐句判断相关性，必要时深入子社区，直到用完"相关性测试预算"；预算越大质量越高、成本越高。它连实体和关系类型都没有，只有名词短语和"一起出现过"。Microsoft Discovery 的知识库索引就建在 LazyGraphRAG 上。按"理解发生在什么时候"排成光谱：LazyGraphRAG 在查询时理解，GraphRAG 在索引时让模型自己理解，本体先行在索引前由专家定结构、索引时让模型按结构填。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 310672df
