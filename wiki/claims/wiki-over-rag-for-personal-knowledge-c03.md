---
title: "LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并"
id: wiki-over-rag-for-personal-knowledge-c03
tags:
  - wiki
  - claim
---

### Claim: LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并
- **ID**：wiki-over-rag-for-personal-knowledge-c03
- **关于**：[[wiki-over-rag-for-personal-knowledge]]、[[llm-wiki]]
- **关于关系**：[[wiki-over-rag-for-personal-knowledge]] `grounds` [[llm-wiki]]
- **来源**：[[2026-04-23-周四]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 LLM Wiki/RAG（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 原计划将 LLM Wiki 与 RAG 合并为 Azure 企业级方案（Azure AI Search + CosmosDB Gremlin + OmniRAG 路由），实际使用 LLM Wiki 后发现两者本质不同：Wiki 是"编译一次持续维护"（writing a book），RAG 是"每次查询重新检索"（search）。强行合并增加复杂度但未增加核心价值。该方案已取消。
