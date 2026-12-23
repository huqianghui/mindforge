---
title: "GraphRAG 的输出里实体有类型、关系没有类型——relationships 表只有 source、target、description 和 weight，一条边的含义全在那句描述里"
id: graphrag-c01
tags:
  - wiki
  - claim
---

### Claim: GraphRAG 的输出里实体有类型、关系没有类型——relationships 表只有 source、target、description 和 weight，一条边的含义全在那句描述里
- **ID**：graphrag-c01
- **关于**：[[graphrag]]
- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-06｜支持｜[microsoft.github.io/graphrag/index/outputs/](https://microsoft.github.io/graphrag/index/outputs/)
  - 推断｜2026-12-03｜支持｜[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **复核**：2026-12-06 确认——依据：GraphRAG Outputs 文档 https://microsoft.github.io/graphrag/index/outputs/ ：entities 的 type 默认 organization / person / geo / event（可配置或自动调优），relationships 字段为 source、target、description、weight、combined_degree、text_unit_ids，"This is also the edge list for the graph"

> entities 表有 title、type、description（模型对该实体全部描述的汇总）和出现次数、度数。另有一张可选的 covariates 表抽取带类型的论断，但文档说它主要用来识别欺诈这类恶意行为，"not useful for all datasets"。GraphRAG 的目标是检索和生成摘要：在图上划分社区，再让模型给每个社区写报告，回答全局主题类问题。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 41a17aa8
