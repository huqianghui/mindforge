---
title: "开源库现状——microsoft/graphrag 已\"largely in maintenance mode\"、不再加新功能；Fast 索引用 NLP 名词短语与同块共现替代 LLM 抽取，默认 NLTK 主要适合英文；LazyGraphRAG 不在开源库、经 Microsoft Discovery 提供；Azure 上的 Solution Accelerator 2025-05-27 归档"
id: graphrag-c12
tags:
  - wiki
  - claim
---

### Claim: 开源库现状——microsoft/graphrag 已"largely in maintenance mode"、不再加新功能；Fast 索引用 NLP 名词短语与同块共现替代 LLM 抽取，默认 NLTK 主要适合英文；LazyGraphRAG 不在开源库、经 Microsoft Discovery 提供；Azure 上的 Solution Accelerator 2025-05-27 归档
- **ID**：graphrag-c12
- **关于**：[[graphrag]]、[[pike-rag]]
- **来源**：[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-09 核对一致——依据：microsoft/graphrag README（"This project is largely in maintenance mode, and won't be accepting new PRs or implementing new features"，"start small"）；Indexing Methods 文档（Fast 为 NLP 名词短语、同文本单元共现成边、分块 50~100 token，"NLTK + regular expressions … primarily suitable for English"）；Azure-Samples/graphrag-accelerator 页面 "archived by the owner on May 27, 2025"；LazyGraphRAG 博客 "more than 700 times lower query cost"（与 Global Search 质量相当的设置下）
- **支持**：[[pike-rag-c08]] — 两条方法线的开源代码都不再长新能力，处境相同

> Standard 与 Fast 的选择：要高保真实体和图探索用 Standard；主要用 Global 回答总结类问题，Fast 的总结质量也不错、模型成本低得多。中文语料要换 spaCy 中文模型或自写抽取，先小规模验证。作者建议：要"全局型 + 低成本"先用开源 Fast 验证价值，LazyGraphRAG 作为平台能力跟踪、不据此做架构承诺。Azure 上常见三种形态：自建开源库（Azure OpenAI + Blob 存 Parquet + AI Search 或 Cosmos DB 存向量）、PostgreSQL + Apache AGE 图与向量同库、只作 Agentic RAG 之下处理全局型问题的一个工具（作者最推荐）。与 [[pike-rag]] 仓库已归档同一处境。
