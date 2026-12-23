---
title: "OG-RAG 没有查询语言——问题和每个超节点的\"键\"\"值\"各算一次向量相似度、各取 top-k，再每轮选覆盖最多未覆盖相关节点的超边直到覆盖完或达到 L 条；执行它的是公开仓库里的 Python 类 OntoHyperGraphQueryEngine，不是标准中间件"
id: og-rag-c03
tags:
  - wiki
  - claim
---

### Claim: OG-RAG 没有查询语言——问题和每个超节点的"键""值"各算一次向量相似度、各取 top-k，再每轮选覆盖最多未覆盖相关节点的超边直到覆盖完或达到 L 条；执行它的是公开仓库里的 Python 类 OntoHyperGraphQueryEngine，不是标准中间件
- **ID**：og-rag-c03
- **关于**：[[og-rag]]
- **来源**：[[2026-12-14-OG-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **最近核实**：2026-12-14
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-14｜支持｜[[2026-12-14-OG-RAG]]
  - 实验论文｜2026-12-14｜支持｜[OG-RAG: Ontology-Grounded Retrieval-Augmented Generation](https://arxiv.org/abs/2412.15235)｜论文原文
- **复核**：2026-12-14 核对——依据：arXiv 2412.15235v1 §4.2 与算法 2；microsoft/ograg2 仓库 `query_engine/ontograph_query_engine.py`：`get_relevant_hyperedges` 用 NumPy 统计每条超边覆盖的相关节点数、平局取字段更多的那条；`OntoHyperGraphQueryEngine.query()` 接收超图、向量模型和 LLM

> 和 SPARQL 对照：SPARQL 是公开标准，不同客户端用同一套语法查 RDF 图；OG-RAG 的接口只是一个 Python 方法，检索策略写死在代码里。要让多个应用复用，得自己把"问题 + 返回条数 → 事实组"包成 API。把"超边—节点"成员关系存进关系表，也能直接用 SQL 查"哪条超边同时包含北京和 2026 年"。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 实验论文 + 代码核对→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8eff6753
