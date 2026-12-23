---
title: "推理机可以把 A ⊑ ∃r.B 形式的推论预先物化成类级三元组 (A, r, B)、和注释一起存进同一张 RDF 图，再用 SPARQL 的 SELECT / ASK / DESCRIBE 查——查询方只查一条边，拿到的可能是多步推理才得到的结论"
id: owl-c05
tags:
  - wiki
  - claim
---

### Claim: 推理机可以把 A ⊑ ∃r.B 形式的推论预先物化成类级三元组 (A, r, B)、和注释一起存进同一张 RDF 图，再用 SPARQL 的 SELECT / ASK / DESCRIBE 查——查询方只查一条边，拿到的可能是多步推理才得到的结论
- **ID**：owl-c05
- **关于**：[[owl]]
- **来源**：[[2026-12-14-OA-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **最近核实**：2026-12-14
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-14｜支持｜[[2026-12-14-OA-RAG]]
  - 实验论文｜2026-12-14｜支持｜[OA-RAG: Ontology-based Agentic RAG for Faithful LLM Reasoning](https://arxiv.org/html/2610.36335v1)｜论文原文；阅读笔记见来源
- **复核**：2026-12-14 核对——依据：arXiv 2610.36335v1 §3 与附录 A："decides ASK and SELECT queries over the entailment closure of the ontology, precomputed with the OWL EL reasoner Whelk and stored in Oxigraph"；数据集用 ELK 与 HermiT 构建和校验

> SELECT 返回变量绑定，ASK 检查模式是否存在，DESCRIBE 返回资源描述。推论物化之后，Agent 不必会写推理规则，也不必等推理机在线运行；代价是本体一改就要重算闭包。和 Text2SQL 的对照见 [[oa-rag]]。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 实验论文→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c707df96
