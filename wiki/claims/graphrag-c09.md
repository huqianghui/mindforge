---
title: "问题分三类，只有两类需要图——全局型（整体在讲什么、反复出现的模式，对应 Global）、关联型（某个实体和哪些有关，对应 Local / DRIFT）；精确事实型交给向量 RAG、Agentic RAG 或 PIKE-RAG"
id: graphrag-c09
tags:
  - wiki
  - claim
---

### Claim: 问题分三类，只有两类需要图——全局型（整体在讲什么、反复出现的模式，对应 Global）、关联型（某个实体和哪些有关，对应 Local / DRIFT）；精确事实型交给向量 RAG、Agentic RAG 或 PIKE-RAG
- **ID**：graphrag-c09
- **关于**：[[graphrag]]、[[agentic-rag]]、[[pike-rag]]
- **关于关系**：[[graphrag]] `contrasts` [[agentic-rag]]
- **来源**：[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-08｜支持｜[[RAG系列03：GraphRAG的适用边界]]

> 全局型就是 GraphRAG 论文说的 query-focused summarization：答案要先读完全部资料再归纳，是结构问题不是精度问题。多数企业知识库的问题日志里精确事实型占大头，全局型是少数，但往往是管理层最想问的。先看自己日志里三类各占多少，决定值不值得建图。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 41d6d974
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 graphrag `contrasts` agentic-rag；agenti…→graphrag `contrasts` agentic-rag｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 a0170b5b
