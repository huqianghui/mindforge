---
title: "RAG Architecture Comparison"
created: "2026-04-13"
updated: "2026-12-15"
tags:
  - wiki
  - concept
  - rag
  - search
  - qmd
  - fabric-iq
aliases:
  - "RAG"
  - "RAG 架构对比"
related:
  - "[[llm-wiki]]"
  - "[[wiki-over-rag-for-personal-knowledge]]"
  - "[[context-engineering]]"
  - "[[graphrag]]"
  - "[[fabric-iq]]"
  - "[[agentic-rag]]"
  - "[[og-rag]]"
  - "[[pike-rag]]"
  - "[[rag-staged-rollout]]"
---

# RAG Architecture Comparison

## 摘要

RAG 把知识从模型参数里拿出来，放到可检索、可更新、可追溯的外部存储里，回答时按需取用，代价是答案质量的上限变成了检索质量。基础 RAG 隐含三个前提——答案在一两段里、问题和正文长得像、Top-K 拼起来就能答，常见架构都是在它上面加一个部件来补其中一个前提。按知识加工 / 索引 / 查询 / 生成四个环节看，[[agentic-rag]] 只改查询，[[graphrag]] 与 [[pike-rag]] 都重做知识加工但写进去的不同，三者是叠加而不是替代；落地方法见 [[rag-staged-rollout]]。

个人级 RAG（qmd）与企业级 RAG（Foundry IQ + Fabric IQ）在架构上有本质差异。qmd 使用 BM25 + vector + HyDE 三重混合检索实现"个人文件最佳搜索"；Foundry IQ 提供 LLM 驱动的查询分解和多源并行检索。Fabric IQ 定义数据含义（ontology + graph），Foundry IQ 检索与合成答案，两者构成互补的语义基础 + agentic 检索架构。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[rag-architecture-comparison-c01]] qmd 与 Foundry IQ 定位不同（可用 · active）
- [[rag-architecture-comparison-c02]] Fabric IQ 与 Foundry IQ 互补（可用 · active）
- [[rag-architecture-comparison-c03]] 知识图谱是个人与企业 RAG 的关键差距（待验证 · active）
- [[rag-architecture-comparison-c04]] Azure 企业级 LLM Wiki 架构——AI Search 做语义检索、图这一层改用 Fabric 里的 Graph、OmniRAG 路由（待验证 · outdated）
- [[rag-architecture-comparison-c05]] 知识加工不变时，查询这一环的效果取决于让不让模型自己决定"搜什么、读哪里、什么时候够"——AgenticRAG 用 Search / Find / Open / Summarize 四个工具迭代检索，BRIGHT 上 R@1 从单次检索的 8.41% 升到 49.6%，无需训练；条款被切断、术语对不上这类失败要靠改知识加工（可用 · active）
- [[rag-architecture-comparison-c06]] 在 AgenticRAG 论文的 BRIGHT 消融里（知识已在索引、不训练），多轮自主检索是唯一带来质变的因素——多子查询、文档内定位、上下文压缩都只是效率或可扩展性优化；落地按复杂度路由、设迭代上限（可用 · active）
- [[rag-architecture-comparison-c07]] Azure AI Search 的 Agentic Retrieval 以查询规划与并行子查询为核心——文档内深读与中途压缩要自己补，有界多轮规划已在预览中出现（可用 · active）
- [[rag-architecture-comparison-c08]] RAG 补的是模型知识的三个边界——不知道私有数据、知识有截止日期、没有依据时也会编；代价是答案质量的上限变成检索质量（待验证 · active）
- [[rag-architecture-comparison-c09]] RAG、微调、长上下文分工不同——RAG 注入事实（可追溯、改文档即生效），微调改行为（风格、格式、术语用法、做题套路），长上下文适合文档少、一次性的任务；三者常叠加（待验证 · active）
- [[rag-architecture-comparison-c10]] 基础 RAG 隐含三个前提，各被一类问题打破——答案在一两段里（全局归纳问题 → GraphRAG）、问题和正文长得像（术语与字面精确 → Hybrid 与术语标签）、Top-K 拼起来就能答（噪声、条款切断、多条件 → 重排、结构切分、问题分解）（待验证 · active）
- [[rag-architecture-comparison-c11]] 七种常见架构都是"基础 RAG 加一个部件"；重排不改索引、性价比最高，Hybrid（向量 + BM25 + RRF，再加语义排序）是基线调优里收益最稳的一步（待验证 · active）
- [[rag-architecture-comparison-c12]] 按知识加工、索引、查询、生成四个环节定位，Agentic RAG 只改查询，GraphRAG 与 PIKE-RAG 都重做知识加工但写进去的不同——写进去什么决定能回答什么，所以三者叠加：离线把知识侧产物写成检索字段，在线按问题类型路由（待验证 · active）
- [[rag-architecture-comparison-c13]] OG-RAG 是改知识加工的第四种做法——结构由人用本体事先定好、实例交给 LLM 按结构填，检索时整组召回；它和 GraphRAG、PIKE-RAG 出自微软不同团队，前后差几个月，后两者都拿 GraphRAG 做基线却互不引用，是对 GraphRAG 专业领域短板的两种独立回应（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[continual-self-improving-ai-c03]] EntiGraph + RAG 优于纯 RAG（可用 · active）
- [[enterprise-ontology-c23]] 专家定栏目、LLM 往栏目里填——专家时间只花在三处：定 5~10 个实体类型与关系（从主数据表或 LLM 草稿删改）、裁决栏目外的候选池、给出黄金集与分层抽样判卷标准；与 PIKE-RAG 的关系是"本体做骨架、PIKE 供血"（待验证 · active）
- [[llm-wiki-c03]] 在个人长期积累、知识以概念与关联为主的场景下，LLM Wiki 把编译结果和好的回答写回库里，知识随时间累积（复利）；传统 RAG 每次从原始碎片重新检索，不留积累（待验证 · active）
- [[llm-wiki-c05]] LLM Wiki 模型——"RAG = search, LLM Wiki = writing a book"（待验证 · active）
- [[rag-staged-rollout-c01]] 路由比替换划算——一个客户案例里，全部问题混评时 GraphRAG 不优于基线 RAG，只把它擅长的全局型、关联型问题和基线得分偏低的问题交给它，两类都有提升（已验证 · active）
- [[wiki-over-rag-for-personal-knowledge-c03]] LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并（待验证 · active）

**说明本页关联的 Claim**

- [[agentic-rag]] `is-a` 本页：[[rag-architecture-comparison-c05]]、[[rag-architecture-comparison-c12]]
- [[continual-self-improving-ai]] `contrasts` 本页：[[continual-self-improving-ai-c03]]
- [[enterprise-ontology]] `grounds` 本页：[[enterprise-ontology-c23]]
- [[graphrag]] `is-a` 本页：[[rag-architecture-comparison-c10]]、[[rag-architecture-comparison-c12]]
- [[llm-wiki]] `contrasts` 本页：[[llm-wiki-c03]]、[[llm-wiki-c05]]
- [[og-rag]] `is-a` 本页：[[rag-architecture-comparison-c13]]
- [[pike-rag]] `is-a` 本页：[[rag-architecture-comparison-c12]]
- 本页 `contrasts` [[wiki-over-rag-for-personal-knowledge]]：[[wiki-over-rag-for-personal-knowledge-c03]]
- [[rag-staged-rollout]] `implements` 本页：[[rag-staged-rollout-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c07）
- 2026-12-15：/extract-knowledge 收入 RAG 系列 02 的 OG-RAG 一节与 OG-RAG 论文笔记：新增 1 条（第四种改法与微软三条线）；"四环节定位"一条漂移复核确认。新建子页 [[og-rag]]，[[oa-rag]] 作为 [[agentic-rag]] 的变种建页。
- 2026-12-09：/extract-knowledge 收入 RAG 系列 01、02：新增 5 条（三个边界、与微调和长上下文的分工、三个前提、七种架构与 Hybrid、四环节定位与叠加），摘要补 RAG 总体定位一段。新建子页 [[agentic-rag]]、[[pike-rag]]（alias「PIKE-RAG」从 [[graphrag]] 移入）与方法 [[rag-staged-rollout]]；"路由比替换划算"记在方法页。
- 2026-12-06：GraphRAG 系列 01、02 建 [[graphrag]] 作本页子页（GraphRAG / LazyGraphRAG / PIKE-RAG 归口该页）；Fabric IQ 新版建 [[fabric-iq]]，"Fabric IQ 与 Foundry IQ 互补"一条里定义含义那一半的细节见该页。
- 2026-11-24：/revalidate——"Azure 企业级 LLM Wiki 架构"降级 0.5 → 0.4（图层产品选择变化、成本未核实）。
- 2026-11-24：/extract-knowledge 补抽 AgenticRAG 论文笔记（按书、论文、文章按同一标准提取的原则补抽偏薄内容），新增消融与落地建议、Azure 产品对照两条。
- 2026-11-16：完备性补抽 [[2026-05-28-AgenticRAG]]，新增 1 条 Claim。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2、待定 1
- 2026-12-21：[[rag-architecture-comparison-c05]] 按冲突 #11 收窄："检索质量的上限"改为"知识加工不变时查询这一环的效果"，撤销理论（长效）标记

## 关联概念

- [[wiki-over-rag-for-personal-knowledge]] — `contrasts` 该决策从个人知识管理角度论证 Wiki 优于 RAG 的选型逻辑
- [[context-engineering]] — `part-of` RAG 是上下文供应链里"即时检索"那一段；agentic 检索里的 Summarize 就是上下文压缩

## 关联方法


## 来源日记

- [[RAG系列01：基础RAG的三个前提]] — 三个边界、与微调和长上下文的分工、三个前提、七种架构
- [[RAG系列02：三种方案各改了哪一环]] — 四环节定位三种方案、叠加与路由；12-14 补 OG-RAG 作为第四种改法
- [[2026-12-14-OG-RAG]] — OG-RAG 与 GraphRAG、PIKE-RAG 的关系（详见 [[og-rag]]）

- [[GraphRAG系列01：GraphRAG的图和本体的图]] — GraphRAG 与本体不在同一层（详见 [[graphrag]]）
- [[2026-05-28-AgenticRAG]] — 把检索控制权交给模型：四工具迭代与消融
- [[qmd与Foundry-IQ的RAG能力对比]] — RAG 对比分析
- [[2026-04-12-周日]] — Azure 企业级 LLM Wiki 架构方案探索

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 rag-architecture-comparison `part-of` context-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 f6ba3459
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 rag-architecture-comparison `contrasts` llm-wiki｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 029143ad
