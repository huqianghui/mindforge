---
title: "路由比替换划算——一个客户案例里，全部问题混评时 GraphRAG 不优于基线 RAG，只把它擅长的全局型、关联型问题和基线得分偏低的问题交给它，两类都有提升"
id: rag-staged-rollout-c01
tags:
  - wiki
  - claim
---

### Claim: 路由比替换划算——一个客户案例里，全部问题混评时 GraphRAG 不优于基线 RAG，只把它擅长的全局型、关联型问题和基线得分偏低的问题交给它，两类都有提升
- **ID**：rag-staged-rollout-c01
- **关于**：[[rag-staged-rollout]]、[[graphrag]]
- **关于关系**：[[graphrag]] `part-of` [[rag-staged-rollout]]
- **来源**：[[RAG系列01：基础RAG的三个前提]]、[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验

> 同一组真实问题分别用三套方案作答、LLM 打分；混评时 GraphRAG 的上下文得分和对标准答案的得分都没高于基线，因为问题集大多是精确事实型。公开基准指向同一结论：PIKE-RAG 论文里 GraphRAG Local 的 EM 是 0 / 0 / 0.6，准确率却不低（见 [[graphrag]]）。单一客户案例，具体数字未在文章中给出。
