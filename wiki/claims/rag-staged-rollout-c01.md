---
title: "路由比替换划算——一个客户案例里，全部问题混评时 GraphRAG 不优于基线 RAG，只把它擅长的全局型、关联型问题和基线得分偏低的问题交给它，两类都有提升"
id: rag-staged-rollout-c01
tags:
  - wiki
  - claim
---

### Claim: 路由比替换划算——一个客户案例里，全部问题混评时 GraphRAG 不优于基线 RAG，只把它擅长的全局型、关联型问题和基线得分偏低的问题交给它，两类都有提升
- **ID**：rag-staged-rollout-c01
- **关于**：[[rag-staged-rollout]]、[[graphrag]]、[[rag-architecture-comparison]]
- **关于关系**：[[graphrag]] `part-of` [[rag-staged-rollout]]；[[rag-staged-rollout]] `implements` [[rag-architecture-comparison]]
- **来源**：[[RAG系列01：基础RAG的三个前提]]、[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **最近核实**：2026-12-08
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-12-08｜支持｜[[RAG系列01：基础RAG的三个前提]]｜步骤：一个案例里按问题类型分组评测，全部问题混评时 GraphRAG 不优于基线，按类型路由更划算
  - 推断｜2026-12-08｜支持｜[[RAG系列03：GraphRAG的适用边界]]

> 同一组真实问题分别用三套方案作答、LLM 打分；混评时 GraphRAG 的上下文得分和对标准答案的得分都没高于基线，因为问题集大多是精确事实型。公开基准指向同一结论：PIKE-RAG 论文里 GraphRAG Local 的 EM 是 0 / 0 / 0.6，准确率却不低（见 [[graphrag]]）。单一客户案例，具体数字未在文章中给出。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.6→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 acc750f3
- 2026-12-25 14:23｜/edge-claims｜关于 rag-staged-rollout、graphrag→rag-staged-rollout、graphrag、rag-archite…；关于关系 graphrag `part-of` rag-staged-rollout→graphrag `part-of` rag-staged-rollout；r…｜不变｜边 Claim 归位：路由比替换划算（2026-12-25 第三轮，用户确认准则）｜校验 658b8827
