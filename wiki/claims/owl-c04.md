---
title: "OWL 本体同时有形式公理和文字注释两部分——在 OWL 直接语义下注释不影响推理结论、推理机直接忽略；所以\"推理机能算出来\"与\"要读定义文字才知道\"是两类不同的问题"
id: owl-c04
tags:
  - wiki
  - claim
---

### Claim: OWL 本体同时有形式公理和文字注释两部分——在 OWL 直接语义下注释不影响推理结论、推理机直接忽略；所以"推理机能算出来"与"要读定义文字才知道"是两类不同的问题
- **ID**：owl-c04
- **关于**：[[owl]]
- **来源**：[[2026-12-14-OA-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-12-14 核对——依据：arXiv 2610.36335v1 §3："Under OWL direct semantics, annotations do not affect DL entailments and are therefore ignored by DL reasoners"；轻量描述逻辑 EL+ 的概念构造为 ⊤、原子概念、合取、存在限制，公理含一般概念包含、等价与角色包含

> 例：Graduate ⊑ Student、Student ⊑ ∃affiliatedWith.Department，可推出 Graduate ⊑ ∃affiliatedWith.Department。注释（rdfs:label、rdfs:comment、定义、同义词、交叉引用）提供词汇与说明，是"非形式但重要"的领域知识。OA-RAG 正是利用这一区分造了两套题：同一批题，把存在限制从公理里删掉、改写成自然语言追加到定义里，信息仍在本体里，但推理机单靠剩下的公理推不出答案。
