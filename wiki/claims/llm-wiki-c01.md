---
title: "Azure 企业级 LLM Wiki 的一种候选架构：AI Search 为主 + CosmosDB Gremlin 补图"
id: llm-wiki-c01
tags:
  - wiki
  - claim
---

### Claim: Azure 企业级 LLM Wiki 的一种候选架构：AI Search 为主 + CosmosDB Gremlin 补图
- **ID**：llm-wiki-c01
- **关于**：[[llm-wiki]]
- **来源**：[[2026-04-12-周日]]
- **首次出现**：2026-04-12
- **最近更新**：2026-11-07
- **置信度**：0.4
- **状态**：active
- **证据类型**：理论
- **复核**：2026-11-07 降级——依据：vault 内更新的决策页 wiki/decisions/wiki-over-rag-for-personal-knowledge.md（2026-04-23）写明：原计划合并为 AI Search + CosmosDB Gremlin 方案，实际使用后发现两者是不同范式；wiki/concepts/rag-architecture-comparison.md 仍保留该方案作企业级参考

> **现行结论（2026-11-07 降级）**：改为'仅作为企业级的一种候选架构，个人场景已被决策页否定'
>
> 以下为原记录：
> AI Search 承担文档/向量存储 + 混合检索（BM25 + Vector）+ 语义重排的搜索主体角色；CosmosDB Gremlin API 专注于 Entity + Relationship 的存储与多跳遍历——对应 Obsidian 的 Graph View / Backlinks / `[[wikilinks]]`。CosmosDB 不做文档/向量主存储。
