---
title: "PIKE-RAG 越偏精确检索优势越大、越偏开放生成差距越小——中文 LawBench 法条背诵 GPT-4 判准确率 GraphRAG Local 16.6 对 PIKE 90.1，法律咨询 58.8 对 61.7"
id: pike-rag-c06
tags:
  - wiki
  - claim
---

### Claim: PIKE-RAG 越偏精确检索优势越大、越偏开放生成差距越小——中文 LawBench 法条背诵 GPT-4 判准确率 GraphRAG Local 16.6 对 PIKE 90.1，法律咨询 58.8 对 61.7
- **ID**：pike-rag-c06
- **关于**：[[pike-rag]]、[[graphrag]]
- **关于关系**：[[pike-rag]] `contrasts` [[graphrag]]
- **来源**：[[RAG系列04：PIKE-RAG把专业知识写进知识库]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **最近核实**：2026-12-08
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-08｜支持｜[[RAG系列04：PIKE-RAG把专业知识写进知识库]]
  - 实验论文｜2026-12-08｜支持｜[PIKE-RAG: sPecIalized KnowledgE and Rationale Augmented Generation](https://arxiv.org/abs/2501.11551)｜论文原文
- **复核**：2026-12-09 核对一致——依据：arXiv 2501.11551v4 Table 10（Acc）：LawBench 1-1 为 16.60 / 90.12，3-8 为 58.80 / 61.72（列为 GraphRAG Local / Ours N=5）；README 写明已在 "industrial manufacturing, mining, and pharmaceuticals" 测试

> 法律、法规、标签规范、SOP 这类知识库同构——条文多、术语严，问题要"先找到条文、再套到情景"。PIKE 强在 L1、L2，不是万能。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 实验论文→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8a302e08
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 pike-rag `contrasts` graphrag；graphrag …→pike-rag `contrasts` graphrag｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 eda7741f
