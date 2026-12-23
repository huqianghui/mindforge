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
- **关于关系**：[[oa-rag]] `uses` [[owl]]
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
  - 实验论文｜2026-12-14｜支持｜[OA-RAG: Ontology-based Agentic RAG for Faithful LLM Reasoning](https://arxiv.org/html/2610.36335v1)｜论文原文
- **复核**：2026-12-14 核对——依据：arXiv 2610.36335v1 §2："Most existing methods, however, assume a fully symbolic problem representation ... we study a hybrid setting in which the relevant premises span formal axioms, informal annotations, and the LLM's parametric knowledge"

> Text2SQL 配上数据字典也能写递归 SQL 沿分类层级往上查，但规则每次都要模型自己写对；OWL 2 QL 为了能改写成 SQL 恰好砍掉传递关系和关系链（见 [[owl]]），这正是 Text2SQL 最吃力、推理机最擅长的部分。两者可以叠加：把推理机算出的分类结果同步进关系表，前端照样用 Text2SQL，查到的已经包含推理结果。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 文献（相关工作）+ 判断→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d82b74e6
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→oa-rag `uses` owl｜不变｜补「关于关系」：这条 Claim 说明了 oa-rag uses owl｜校验 db16f294
