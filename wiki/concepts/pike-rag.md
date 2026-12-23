---
title: "PIKE-RAG"
created: "2026-12-09"
updated: "2026-12-15"
tags:
  - wiki
  - concept
  - pike-rag
  - rag
  - knowledge-atomizing
aliases:
  - "专业知识增强检索"
  - "PIKE-RAG"
  - "知识原子化"
  - "Knowledge Atomizing"
  - "KAR3"
related:
  - "[[rag-architecture-comparison]]"
  - "[[graphrag]]"
  - "[[agentic-rag]]"
  - "[[og-rag]]"
  - "[[enterprise-ontology]]"
  - "[[rag-staged-rollout]]"
---

# PIKE-RAG（专业知识增强检索）

## 摘要

PIKE-RAG（sPecIalized KnowledgE and Rationale Augmented Generation）是微软亚洲研究院针对专业领域问答的 RAG 方案。它的判断是：专业问题答不对，往往不是检索不够准，而是专业知识从一开始就没进知识库——文档结构、术语体系、"这段话能回答什么"、跨块关联四样都缺。对应的四种离线手段由 LLM 自动生产：按结构切分并记住出处路径、从语料归纳术语标签、为每个分块生成原子问题、蒸馏跨块知识；在线侧的知识感知分解让子问题对着原子问题库提。

在 RAG 的四个环节（知识加工 / 索引 / 查询 / 生成）里，它和 [[graphrag]] 都重做了第 ① 环，但写进去的东西不同：GraphRAG 写语料的整体结构、为全局型问题设计，PIKE-RAG 写"专业知识怎么被找到"、为多跳精确答案设计。它的在线部分和 [[agentic-rag]] 同源，差别在知识侧。它也还不是知识图谱：没有实体节点、类型化的边和实体消解，这三样正是 [[enterprise-ontology]] 能补的。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[pike-rag-c01]] 专业问题答不对的四种缺失（文档结构 / 术语体系 / 可回答性 / 关联关系）对应 PIKE-RAG 的四种离线手段；开源仓库实现了前三种，前三种的产物都能作为字段写进现有检索索引（可用 · active）
- [[pike-rag-c02]] 原子问题（知识原子化）是 PIKE-RAG 最独特的一步——为每个分块生成"这段话能回答的问题"，让问句对问句匹配；ICML 2025 消融里换成陈述文本，MuSiQue 准确率 62.6 → 55.2、2WikiMultiHopQA 82.2 → 69.8（可用 · active）
- [[pike-rag-c03]] 单有原子问题库不够，要和分解耦合——不分解、只换成"分块 + 原子问题"的分层检索，与普通检索几乎持平；耦合之后，MuSiQue 上 KAR3 62.6，几种 agent 式多跳方法在 49~56 之间（可用 · active）
- [[pike-rag-c04]] PIKE-RAG 还不是知识图谱——开源检索器把原子问题和分块放在两个向量集合里、靠来源分块 ID 关联，缺实体节点、类型化的边和实体消解；精确问答强、证据链清楚，按 schema 查询的问题只能靠逐步分解去凑（可用 · active）
- [[pike-rag-c05]] PIKE-RAG 不需要专家审索引，只需要 30~50 条"问过的问题 + 已知答案 + 出处"；失败时能从中间产物看出哪一跳断了，三种断法各有确定的局部修法（待验证 · active）
- [[pike-rag-c06]] PIKE-RAG 越偏精确检索优势越大、越偏开放生成差距越小——中文 LawBench 法条背诵 GPT-4 判准确率 GraphRAG Local 16.6 对 PIKE 90.1，法律咨询 58.8 对 61.7（可用 · active）
- [[pike-rag-c07]] 成本量级——离线按每块 2~3 次 LLM 调用估，1 万页约 1.5~2 亿 token（mini 级模型百美元量级、GPT-4o 级千美元量级），更新只重跑变化的分块；在线迭代分解每问 3~6 次调用，只给 L2 多跳依赖问题（待验证 · active）
- [[pike-rag-c08]] microsoft/PIKE-RAG 仓库已归档、只读，最后一次推送在 2025-09-10——引用它的代码作参考实现可以，不要指望上游继续演进（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agentic-rag-c03]] 普通 agent 式多跳方法（Self-Ask、IRCoT、Iter-RetGen）的分解器不知道库里有什么，子问题常常落空；MuSiQue 上几种方法准确率在 49~56 之间，彼此接近（可用 · active）
- [[enterprise-ontology-c23]] 专家定栏目、LLM 往栏目里填——专家时间只花在三处：定 5~10 个实体类型与关系（从主数据表或 LLM 草稿删改）、裁决栏目外的候选池、给出黄金集与分层抽样判卷标准；与 PIKE-RAG 的关系是"本体做骨架、PIKE 供血"（待验证 · active）
- [[graphrag-c03]] PIKE-RAG 的核心不是实体关系图，而是多层异构图、用原子问题做索引和按知识拆解任务；问题按难度分 L1~L4，同一个问题属于哪一类会随知识库里有什么而变（可用 · active）
- [[graphrag-c09]] 问题分三类，只有两类需要图——全局型（整体在讲什么、反复出现的模式，对应 Global）、关联型（某个实体和哪些有关，对应 Local / DRIFT）；精确事实型交给向量 RAG、Agentic RAG 或 PIKE-RAG（待验证 · active）
- [[graphrag-c12]] 开源库现状——microsoft/graphrag 已"largely in maintenance mode"、不再加新功能；Fast 索引用 NLP 名词短语与同块共现替代 LLM 抽取，默认 NLTK 主要适合英文；LazyGraphRAG 不在开源库、经 Microsoft Discovery 提供；Azure 上的 Solution Accelerator 2025-05-27 归档（可用 · active）
- [[og-rag-c07]] OG-RAG、GraphRAG、PIKE-RAG 都出自微软，但来自不同团队，不是一条演进线——GraphRAG（微软研究院，2024-04）先打底，OG-RAG（微软研究院西雅图，2024-12）与 PIKE-RAG（微软亚洲研究院，2025-01）都拿 GraphRAG 做基线，彼此没有引用、代码也不互相依赖，是对 GraphRAG 专业领域短板的两种独立回应：一个让人用本体定结构，一个让 LLM 从语料里归纳结构（可用 · active）
- [[rag-architecture-comparison-c12]] 按知识加工、索引、查询、生成四个环节定位，Agentic RAG 只改查询，GraphRAG 与 PIKE-RAG 都重做知识加工但写进去的不同——写进去什么决定能回答什么，所以三者叠加：离线把知识侧产物写成检索字段，在线按问题类型路由（待验证 · active）
- [[rag-architecture-comparison-c13]] OG-RAG 是改知识加工的第四种做法——结构由人用本体事先定好、实例交给 LLM 按结构填，检索时整组召回；它和 GraphRAG、PIKE-RAG 出自微软不同团队，前后差几个月，后两者都拿 GraphRAG 做基线却互不引用，是对 GraphRAG 专业领域短板的两种独立回应（可用 · active）

**说明本页关联的 Claim**

- [[enterprise-ontology]] `contrasts` 本页：[[enterprise-ontology-c23]]
- [[graphrag]] `contrasts` 本页：[[graphrag-c03]]、[[pike-rag-c06]]
- [[og-rag]] `contrasts` 本页：[[og-rag-c07]]
- 本页 `contrasts` [[enterprise-ontology]]：[[enterprise-ontology-c23]]
- 本页 `contrasts` [[graphrag]]：[[graphrag-c03]]、[[pike-rag-c06]]
- 本页 `contrasts` [[og-rag]]：[[og-rag-c07]]
- 本页 `extends` [[agentic-rag]]：[[agentic-rag-c03]]
- 本页 `is-a` [[rag-architecture-comparison]]：[[rag-architecture-comparison-c12]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-15：漂移复核——成本量级一条确认；补与 [[og-rag]] 的对照（两者互不引用，见该页）。
- 2026-12-09：/extract-knowledge 建页（RAG 系列 04 为专文，解除 2026-12-06 HOLD；全库提到 PIKE-RAG 的文章 7 篇）。alias「PIKE-RAG」从 [[graphrag]] 移入本页；[[graphrag]] 里出自 GraphRAG 系列 01 的 PIKE-RAG 一条保留在原处。原子问题（knowledge-atomizing）不单独建页，作本页 Claim 与 alias。论文与 ICML 2025 数字逐项核对一致；仓库已归档为本次核对新发现。

## 关联概念

- [[rag-architecture-comparison]] — `is-a` 一种重做知识加工、为多跳精确答案设计的 RAG
- [[graphrag]] — `contrasts` 都重做第 ① 环：PIKE 写"知识怎么被找到"、答案短而确定；GraphRAG 写整体结构、答案是综述式
- [[og-rag]] — `contrasts` 同为对 GraphRAG 短板的回应：LLM 从语料归纳结构 vs 人用本体定结构；论文与代码互不引用
- [[agentic-rag]] — `extends` 在线分解与 agentic 多跳同源，增量在分解对着原子问题库提
- [[enterprise-ontology]] — `contrasts` 有链接的文本，还不是知识图谱；本体补实体节点、类型化的边和实体消解

## 关联方法

- [[rag-staged-rollout]] — `part-of` 演进路线第 3 步（知识侧）：切分、标签、原子问题作为字段写进现有索引，黄金集 A/B 不达门槛就停

## 来源日记

- [[RAG系列04：PIKE-RAG把专业知识写进知识库]] — 四种缺失与四种手段、原子问题消融、还不是知识图谱、知识感知分解、诊断表、成本与三步路径
- [[RAG系列02：三种方案各改了哪一环]] — 四环节定位、与 GraphRAG 的 EM / 准确率对照、离线字段 + 在线路由的叠加
- [[RAG系列05：LLM抽取的知识怎么保证正确]] — 本体做骨架、PIKE 供血的五处对接
- [[2026-12-08-周二]] — RAG 系列 01~05 成文

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 pike-rag `is-a` rag-architecture-comparison；去掉关系 pike-rag `part-of` rag-architecture-comparison｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 27459e4d
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 pike-rag `part-of` rag-staged-rollout｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 27459e4d
