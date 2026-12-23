---
title: "OG-RAG 是改知识加工的第四种做法——结构由人用本体事先定好、实例交给 LLM 按结构填，检索时整组召回；它和 GraphRAG、PIKE-RAG 出自微软不同团队，前后差几个月，后两者都拿 GraphRAG 做基线却互不引用，是对 GraphRAG 专业领域短板的两种独立回应"
id: rag-architecture-comparison-c13
tags:
  - wiki
  - claim
---

### Claim: OG-RAG 是改知识加工的第四种做法——结构由人用本体事先定好、实例交给 LLM 按结构填，检索时整组召回；它和 GraphRAG、PIKE-RAG 出自微软不同团队，前后差几个月，后两者都拿 GraphRAG 做基线却互不引用，是对 GraphRAG 专业领域短板的两种独立回应
- **ID**：rag-architecture-comparison-c13
- **关于**：[[rag-architecture-comparison]]、[[og-rag]]、[[graphrag]]、[[pike-rag]]
- **关于关系**：[[og-rag]] `is-a` [[rag-architecture-comparison]]
- **来源**：[[RAG系列02：三种方案各改了哪一环]]、[[2026-12-14-OG-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **最近核实**：2026-12-14
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-14｜支持｜[[RAG系列02：三种方案各改了哪一环]]
  - 推断｜2026-12-14｜支持｜[[2026-12-14-OG-RAG]]
  - 实验论文｜2026-12-14｜支持｜[OG-RAG: Ontology-Grounded Retrieval-Augmented Generation](https://arxiv.org/abs/2412.15235)｜论文原文

> 四环节对照表加一列：OG-RAG 写进知识库的是按本体抽出的事实组（键值对集合），擅长条件和结果要一起拿回的规则型事实，答案短、依据是成组的字段，更新按文档重抽、本体改版要整体重抽。叠加做法里，制度、规程这类文档可以借 OG-RAG 按审定的字段模板抽成事实记录，作为子文档写进同一个索引。它算是"让错有定义"的一种折中：专家只审结构，但填出来的值对不对、全不全，论文没有单独评估。引用与代码核对见 [[og-rag]]。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 文献核对 + 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、实验论文/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4124e71d
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 og-rag `part-of` rag-architecture-compa…→og-rag `is-a` rag-architecture-comparis…｜不变｜关系类型按用户裁决改写：og-rag part-of rag-architecture-comparison｜校验 9d6a8db7
