---
title: "OA-RAG 和 Text2SQL 骨架相同（LLM 把自然语言翻成形式查询、交给确定性引擎），差别有二——规则放在哪、由谁执行（数据字典里的规则每次靠模型正确应用，本体公理由推理机统一解释、预先算好）；以及前提从哪来（Text2SQL 假设问题能完全用库的词汇表达，OA-RAG 研究前提分散在公理、注释和模型知识里的混合情况）"
id: oa-rag-c07
tags:
  - wiki
  - claim
---

### Claim: OA-RAG 和 Text2SQL 骨架相同（LLM 把自然语言翻成形式查询、交给确定性引擎），差别有二——规则放在哪、由谁执行（数据字典里的规则每次靠模型正确应用，本体公理由推理机统一解释、预先算好）；以及前提从哪来（Text2SQL 假设问题能完全用库的词汇表达，OA-RAG 研究前提分散在公理、注释和模型知识里的混合情况）
- **ID**：oa-rag-c07
- **关于**：[[oa-rag]]、[[owl]]
- **来源**：[[2026-12-14-OA-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **置信度**：0.6
- **状态**：active
- **证据类型**：文献（相关工作）+ 判断
- **复核**：2026-12-14 核对——依据：arXiv 2610.36335v1 §2："Most existing methods, however, assume a fully symbolic problem representation ... we study a hybrid setting in which the relevant premises span formal axioms, informal annotations, and the LLM's parametric knowledge"

> Text2SQL 配上数据字典也能写递归 SQL 沿分类层级往上查，但规则每次都要模型自己写对；OWL 2 QL 为了能改写成 SQL 恰好砍掉传递关系和关系链（见 [[owl]]），这正是 Text2SQL 最吃力、推理机最擅长的部分。两者可以叠加：把推理机算出的分类结果同步进关系表，前端照样用 Text2SQL，查到的已经包含推理结果。
