---
title: "索引六步——切文本单元、LLM 抽实体关系（可选 claims）、同实体描述归并、Leiden 多层社区检测、LLM 写社区报告、向量化；产物是一组可直接打开检查的 Parquet 表，图抽取约占索引成本的 75%"
id: graphrag-c10
tags:
  - wiki
  - claim
---

### Claim: 索引六步——切文本单元、LLM 抽实体关系（可选 claims）、同实体描述归并、Leiden 多层社区检测、LLM 写社区报告、向量化；产物是一组可直接打开检查的 Parquet 表，图抽取约占索引成本的 75%
- **ID**：graphrag-c10
- **关于**：[[graphrag]]
- **来源**：[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-09 核对一致——依据：GraphRAG Indexing Methods 文档 https://microsoft.github.io/graphrag/index/methods/ ："We estimate graph extraction to constitute roughly 75% of indexing cost"；CLI 文档 `-m, --method <standard|fast|standard-update|fast-update>`

> 表：documents、text_units、entities、relationships、communities、community_reports，以及可选的 covariates（claims）。图是从原文派生的：改一处原文，相关的实体描述、社区和报告都要重算，所以库里有 standard-update、fast-update 增量方法。
