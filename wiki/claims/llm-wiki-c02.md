---
title: "OmniRAG 路由根据查询类型自动选择最优检索路径"
id: llm-wiki-c02
tags:
  - wiki
  - claim
---

### Claim: OmniRAG 路由根据查询类型自动选择最优检索路径
- **ID**：llm-wiki-c02
- **关于**：[[llm-wiki]]
- **来源**：[[2026-04-12-周日]]
- **首次出现**：2026-04-12
- **最近更新**：2026-11-07
- **置信度**：0.45
- **状态**：active
- **证据类型**：理论
- **复核**：2026-11-07 降级——依据：同上：wiki/decisions/wiki-over-rag-for-personal-knowledge.md 第 93 行说明合并方案已不采用；OmniRAG 路由仅是 RAG 内部概念

> **现行结论（2026-11-07 降级）**：限定为'RAG 侧的混合检索路由思路'，不再与 LLM Wiki 绑定
>
> 以下为原记录：
> 语义/关键词查询走 AI Search（主路径），关系/遍历查询走 CosmosDB Gremlin（补充路径），复合查询先 Gremlin 图遍历缩小范围再 AI Search 精排。比单一 Vector RAG 能回答更广泛的问题。
