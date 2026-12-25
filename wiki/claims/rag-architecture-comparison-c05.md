---
title: "知识加工不变时，查询这一环的效果取决于让不让模型自己决定\"搜什么、读哪里、什么时候够\"——AgenticRAG 用 Search / Find / Open / Summarize 四个工具迭代检索，BRIGHT 上 R@1 从单次检索的 8.41% 升到 49.6%，无需训练；条款被切断、术语对不上这类失败要靠改知识加工"
id: rag-architecture-comparison-c05
tags:
  - wiki
  - claim
---

### Claim: 知识加工不变时，查询这一环的效果取决于让不让模型自己决定"搜什么、读哪里、什么时候够"——AgenticRAG 用 Search / Find / Open / Summarize 四个工具迭代检索，BRIGHT 上 R@1 从单次检索的 8.41% 升到 49.6%，无需训练；条款被切断、术语对不上这类失败要靠改知识加工
- **ID**：rag-architecture-comparison-c05
- **关于**：[[rag-architecture-comparison]]、[[agentic-rag]]
- **关于关系**：[[agentic-rag]] `is-a` [[rag-architecture-comparison]]
- **来源**：[[2026-05-28-AgenticRAG]]
- **首次出现**：2026-05-28
- **最近更新**：2026-12-21
- **最近核实**：2026-12-21
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-28｜支持｜[[2026-05-28-AgenticRAG]]
  - 实验论文｜2026-05-28｜支持｜[Agentic RAG（arXiv 2605.05538）](https://arxiv.org/html/2605.05538v1)｜论文原文
- **复核**：2026-12-21 修订（冲突 #11）——依据：[[agentic-rag-c02]]、[[agentic-rag-c03]]、[[rag-architecture-comparison-c12]]；"检索质量的上限"收窄为"知识加工不变时查询这一环的效果"，撤销长效标记

> 传统 RAG 是固定 pipeline：检索一次再生成。AgenticRAG 把检索做成 agent loop：Search 广度召回（每次至多 10 条候选、默认 5 路子查询并行），Find 在指定文档内定位片段，Open 从行号起读整段原文，Summarize 在上下文接近上限时压缩并保留引用 ID。BRIGHT 数据集上 Claude Sonnet 4.5 从单次检索 8.41% R@1 提到 49.6%（Oracle 上限 94%），推理时集成、不需训练。与 Azure AI Search Agentic Retrieval 的分工对应：搜索引擎只负责召回，"读不读、读哪段、要不要再搜"交给模型。论文精读，数字为论文报告值。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.65→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 db8f36b6
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agentic-rag `is-a` rag-architecture-com…｜不变｜边 Claim 归位：论断说明 [[agentic-rag]] `is-a` [[rag-architecture-comparison]]（2026-12-25 用户确认按预判写回）｜校验 f173436d
