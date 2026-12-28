---
title: "OG-RAG、GraphRAG、PIKE-RAG 都出自微软，但来自不同团队，不是一条演进线——GraphRAG（微软研究院，2024-04）先打底，OG-RAG（微软研究院西雅图，2024-12）与 PIKE-RAG（微软亚洲研究院，2025-01）都拿 GraphRAG 做基线，彼此没有引用、代码也不互相依赖，是对 GraphRAG 专业领域短板的两种独立回应：一个让人用本体定结构，一个让 LLM 从语料里归纳结构"
id: og-rag-c07
tags:
  - wiki
  - claim
---

### Claim: OG-RAG、GraphRAG、PIKE-RAG 都出自微软，但来自不同团队，不是一条演进线——GraphRAG（微软研究院，2024-04）先打底，OG-RAG（微软研究院西雅图，2024-12）与 PIKE-RAG（微软亚洲研究院，2025-01）都拿 GraphRAG 做基线，彼此没有引用、代码也不互相依赖，是对 GraphRAG 专业领域短板的两种独立回应：一个让人用本体定结构，一个让 LLM 从语料里归纳结构
- **ID**：og-rag-c07
- **关于**：[[og-rag]]、[[graphrag]]、[[pike-rag]]
- **关于关系**：[[graphrag]] `contrasts` [[og-rag]]；[[pike-rag]] `contrasts` [[og-rag]]
- **来源**：[[2026-12-14-OG-RAG]]、[[RAG系列02：三种方案各改了哪一环]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **最近核实**：2026-12-14
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-14｜支持｜[[2026-12-14-OG-RAG]]
  - 推断｜2026-12-14｜支持｜[[RAG系列02：三种方案各改了哪一环]]
  - 实验论文｜2026-12-14｜支持｜[OG-RAG: Ontology-Grounded Retrieval-Augmented Generation](https://arxiv.org/abs/2412.15235)｜论文原文
  - 实验论文｜2026-12-14｜支持｜[From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130)｜论文原文
  - 实验论文｜2026-12-14｜支持｜[PIKE-RAG: sPecIalized KnowledgE and Rationale Augmented Generation](https://arxiv.org/abs/2501.11551)｜论文原文
- **复核**：2026-12-14 核对——依据：PIKE-RAG arXiv 2501.11551 v1~v4 全文均无"OG-RAG / Ontology-Grounded / ontology / hypergraph"；microsoft/PIKE-RAG 仓库 222 个文件名无相关项；OG-RAG EMNLP 2025 正式版（aclanthology 2025.emnlp-main.1674）未引用 PIKE-RAG，只把 SiReRAG 列为同期工作；两者都以 GraphRAG（Edge 等，arXiv 2404.16130）为基线

> 三者都重做知识加工这一环，差别在写进去的东西和由谁定结构：GraphRAG 是 LLM 通用抽取的实体关系、社区与社区报告，为"整个语料在讲什么"设计；OG-RAG 是按本体模板抽取的事实组，为领域事实被切散、张冠李戴设计；PIKE-RAG 是结构化分块、术语标签和原子问题，为"专业知识没进知识库"设计。团队间有无内部联系，公开资料没有提及。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 文献核对→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、实验论文/支持、实验论文/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c9f47afb
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 og-rag `contrasts` graphrag；graphrag `c…→graphrag `contrasts` og-rag；pike-rag `c…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 3f173b87
