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

### Claim: qmd 与 Foundry IQ 定位不同
- **ID**：rag-architecture-comparison-c01
- **来源**：[[qmd与Foundry-IQ的RAG能力对比]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：Foundry IQ 官方说明为知识库 + agentic retrieval https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq ；qmd 为库内工具无外部变化

> qmd = "best search on your own files on your own device"（BM25 + vector + HyDE），Foundry IQ = enterprise agentic retrieval（LLM 驱动查询分解 + 多源并行检索）。

### Claim: Fabric IQ 与 Foundry IQ 互补
- **ID**：rag-architecture-comparison-c02
- **来源**：[[qmd与Foundry-IQ的RAG能力对比]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：Fabric IQ 为语义层（ontology/graph/data agent），Foundry IQ 做检索 https://learn.microsoft.com/en-us/fabric/iq/overview 与 https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq ；官方还给出把 ontology 暴露为 Foundry IQ knowledge source 的互补用法

> Fabric IQ 定义数据含义（ontology + graph），Foundry IQ 检索与合成答案。

### Claim: 知识图谱是个人与企业 RAG 的关键差距
- **ID**：rag-architecture-comparison-c03
- **来源**：[[qmd与Foundry-IQ的RAG能力对比]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：依据：https://learn.microsoft.com/en-us/fabric/iq/overview 称 ontology 为 preview，可选生成内置 graph model；LPG 与 ISO GQL 细节本轮未在官方页核到

> **现行结论（2026-11-07 修订）**：补“Fabric IQ ontology/graph 为 preview，图模型由 ontology 可选生成”；LPG + GQL 表述待官方页核对
>
> 以下为原记录：
> qmd 缺乏知识图谱能力，Fabric IQ 提供原生 Labeled Property Graph + ISO GQL 支持。

### Claim: Azure 企业级 LLM Wiki 架构——AI Search + CosmosDB Gremlin + OmniRAG 路由
- **ID**：rag-architecture-comparison-c04
- **来源**：[[2026-04-12-周日]]
- **首次出现**：2026-04-12
- **最近更新**：2026-11-24
- **置信度**：0.4
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 降级——依据：[Azure Cosmos DB for Apache Gremlin](https://learn.microsoft.com/en-us/azure/cosmos-db/gremlin) 仍在维护，但 [Gremlin limits](https://learn.microsoft.com/en-us/azure/cosmos-db/gremlin/limits) 页提示新建 OLAP 图或迁移 Gremlin 应用时考虑 Graph in Microsoft Fabric；OmniRAG 的官方说明与成本数字本轮未核到

> **现行结论（2026-11-24 降级）**：这套分工（AI Search 做语义检索、图数据库做关系遍历、复合查询先缩范围再精排）作为思路仍成立，但图这一层的产品选择变了——微软在 Gremlin 文档里把新的图分析与迁移需求引向 Fabric 里的 Graph（与 [[enterprise-ontology]] 里"Fabric IQ Graph 是 LPG 引擎"一条一致）。下面每月约 80~115 美元的成本是 2026-04 的估算，未按当前价格核实，不要直接引用。单一旧来源，置信度降到 0.4。
>
> 原记录：基于 Karpathy LLM Wiki 概念的 Azure 企业级方案：AI Search 做搜索主体（BM25 + Vector + 语义重排），CosmosDB Gremlin API 做 Entity/Relationship 存储与遍历（对应 Obsidian Graph View/Backlinks）。OmniRAG 路由——语义查询走 AI Search，关系查询走 Gremlin 图遍历，复合查询先图遍历缩小范围再 AI Search 精排。小规模成本 ~$80-115/月（AI Search Basic + CosmosDB Serverless）。

### Claim: 检索质量的上限取决于让不让模型自己决定"搜什么、读哪里、什么时候够"——AgenticRAG 用 Search / Find / Open / Summarize 四个工具迭代检索，BRIGHT 上 R@1 从单次检索的 8.41% 升到 49.6%，无需训练
- **ID**：rag-architecture-comparison-c05
- **来源**：[[2026-05-28-AgenticRAG]]
- **首次出现**：2026-05-28
- **最近更新**：2026-11-16
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论（长效）

> 传统 RAG 是固定 pipeline：检索一次再生成。AgenticRAG 把检索做成 agent loop：Search 广度召回（每次至多 10 条候选、默认 5 路子查询并行），Find 在指定文档内定位片段，Open 从行号起读整段原文，Summarize 在上下文接近上限时压缩并保留引用 ID。BRIGHT 数据集上 Claude Sonnet 4.5 从单次检索 8.41% R@1 提到 49.6%（Oracle 上限 94%），推理时集成、不需训练。与 Azure AI Search Agentic Retrieval 的分工对应：搜索引擎只负责召回，"读不读、读哪段、要不要再搜"交给模型。论文精读，数字为论文报告值。

### Claim: 消融说明多轮自主检索是唯一带来质变的因素——多子查询、文档内定位、上下文压缩都只是效率或可扩展性优化；落地按复杂度路由、设迭代上限
- **ID**：rag-architecture-comparison-c06
- **来源**：[[2026-05-28-AgenticRAG]]
- **首次出现**：2026-05-28
- **最近更新**：2026-11-24
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> 消融结果（BRIGHT，R@1）：只允许一次 Search 时 8.41%，是 5.9 倍差距的来源；禁用多子查询 44.84%，召回不降但工具调用多 29%（并行子查询是"用更少轮次覆盖更多"）；禁用语义 Find 46.34%，影响很小；禁用 Summarize 43.34%，对精度没有影响，但长文档、多跳推理时不压缩会溢出 128K 上下文。代价是 token 开销 2.6~7.8 倍，换 5.9 倍召回，作者判断 ROI 为正。落地建议：简单问题仍走单次 RAG（快且便宜），复杂问题走 agentic 流程；先实现多轮检索，再加并行子查询；设迭代上限（论文是 15 轮）并监控 token。定位上它是 ReAct（自主调工具）、PlanRAG（子任务规划）、Self-RAG（自反思）的融合，区别是零训练、兼容企业搜索；Search-R1 这类要用 RL 训检索策略。Summarize 这一步就是 agent 的上下文压缩，适用条件见 [[context-engineering]]。

### Claim: Azure AI Search 的 Agentic Retrieval 只落地了论文里的查询规划与并行子查询——文档内深读、中途压缩、有界循环要自己用编排层补
- **ID**：rag-architecture-comparison-c07
- **来源**：[[2026-05-28-AgenticRAG]]
- **首次出现**：2026-05-28
- **最近更新**：2026-11-24
- **置信度**：0.55
- **状态**：active
- **证据类型**：产品与服务

> 按 2026-05 读论文时的对照：LLM 查询规划（问题拆解）和多子查询并行检索是 Agentic Retrieval 原生内置的；Find / Open 这种文档内动态定位与翻页要用 Function Calling 加 Blob 读取自己做（产品返回的是段落）；Summarize 只有对话历史摘要，没有任务中途压缩；"最多 15 轮"的有界循环要靠外部编排（Copilot agent 或 Semantic Kernel）。论文与产品可以看作同一方向的研究与产品两条线，产品先落地了召回侧。这是产品功能对照，Agentic Retrieval 之后的版本可能已补上部分能力，引用前要按官方文档复核。

### Claim: RAG 补的是模型知识的三个边界——不知道私有数据、知识有截止日期、没有依据时也会编；代价是答案质量的上限变成检索质量
- **ID**：rag-architecture-comparison-c08
- **来源**：[[RAG系列01：基础RAG的三个前提]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）

> 三点合起来：把知识从模型参数里拿出来，放到可检索、可更新、可追溯的外部存储里，回答时按需取用。检索不到、检索错了、检索到却缺上下文，模型再强也答不对，后面所有架构都是在抬高这个上限。

### Claim: RAG、微调、长上下文分工不同——RAG 注入事实（可追溯、改文档即生效），微调改行为（风格、格式、术语用法、做题套路），长上下文适合文档少、一次性的任务；三者常叠加
- **ID**：rag-architecture-comparison-c09
- **来源**：[[RAG系列01：基础RAG的三个前提]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）

> 事实会变、要能追溯，所以企业知识问答的主干是 RAG，微调在 RAG 之上调"怎么说"。上万页的知识库不可能每次都塞进上下文；长上下文里的内容可追溯程度居中——在上下文里但难定位。

### Claim: 基础 RAG 隐含三个前提，各被一类问题打破——答案在一两段里（全局归纳问题 → GraphRAG）、问题和正文长得像（术语与字面精确 → Hybrid 与术语标签）、Top-K 拼起来就能答（噪声、条款切断、多条件 → 重排、结构切分、问题分解）
- **ID**：rag-architecture-comparison-c10
- **来源**：[[RAG系列01：基础RAG的三个前提]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> "过去两年所有质量事件报告里反复出现的根因"这类问题，答案在对全部报告的归纳里，Top-K 只会落在几份报告上——不是 embedding 不够好或 K 不够大，而是检索的单位不对。向量编码的是"像不像"，不是"是不是同一个东西"，型号、编号、条款号这类查询关键词检索一次命中、向量经常漏。七种常见架构（Retrieve-and-rerank、Hybrid、Multimodal、Graph、Agentic Router、Agentic Multi-Agent）都能对回到其中一个前提。

### Claim: 七种常见架构都是"基础 RAG 加一个部件"；重排不改索引、性价比最高，Hybrid（向量 + BM25 + RRF，再加语义排序）是基线调优里收益最稳的一步
- **ID**：rag-architecture-comparison-c11
- **来源**：[[RAG系列01：基础RAG的三个前提]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验

> 重排：先取 50 条，再用交叉编码器把问题和每个候选段一起打分，Azure AI Search 的语义排序器就是这一层，对已有索引直接打开。Hybrid 是 AI Search 默认推荐的组合，"在我做过的基线调优里，这是收益最稳的一步"——作者实测经验，未给数字。Multimodal 两条路里，先用视觉模型把图表转成结构化文本再走文本 RAG 在企业里更常见、更可控。作者判断企业知识库大部分问题在 L1，Hybrid + 重排就能解决；剩下一小部分需要图、分解或知识侧加工，却往往最有价值。

### Claim: 按知识加工、索引、查询、生成四个环节定位，Agentic RAG 只改查询，GraphRAG 与 PIKE-RAG 都重做知识加工但写进去的不同——写进去什么决定能回答什么，所以三者叠加：离线把知识侧产物写成检索字段，在线按问题类型路由
- **ID**：rag-architecture-comparison-c12
- **来源**：[[RAG系列02：三种方案各改了哪一环]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-15
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论
- **漂移复核**：2026-12-15 确认——来源文章 12-14 只加了 OG-RAG 一节、对照表一列和叠加段一句（规则型文档按审定的字段模板抽成事实记录），本条内容不受影响

> 四种方案对照：基础 RAG 写等长切块 + 向量，擅长 L1、答案短；Agentic RAG（AI Search）写切块 + 混合索引，擅长 L1 + 多条件 L2；GraphRAG 写实体、关系、社区层级与报告，擅长整体总结与实体关联，答案长而综述式，更新要重算受影响社区；PIKE-RAG 写结构化分块、标签、原子问题，擅长多跳精确答案与术语专业，按分块局部重跑。推荐组合：离线用 PIKE 的手段生产出处路径、术语标签、原子问题字段写进现有 AI Search 索引，托管 agentic retrieval 不用改就能命中；在线事实型与多条件问题走 agentic retrieval，多跳依赖走 PIKE 迭代分解，全局型路由给 GraphRAG。共同的未决问题：GraphRAG 与 PIKE-RAG 写进知识库的东西都是 LLM 生成、没人担保，见 [[enterprise-ontology]] 里"让错有定义"一条。

### Claim: OG-RAG 是改知识加工的第四种做法——结构由人用本体事先定好、实例交给 LLM 按结构填，检索时整组召回；它和 GraphRAG、PIKE-RAG 出自微软不同团队，前后差几个月，后两者都拿 GraphRAG 做基线却互不引用，是对 GraphRAG 专业领域短板的两种独立回应
- **ID**：rag-architecture-comparison-c13
- **来源**：[[RAG系列02：三种方案各改了哪一环]]、[[2026-12-14-OG-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **置信度**：0.75
- **状态**：active
- **证据类型**：文献核对 + 理论

> 四环节对照表加一列：OG-RAG 写进知识库的是按本体抽出的事实组（键值对集合），擅长条件和结果要一起拿回的规则型事实，答案短、依据是成组的字段，更新按文档重抽、本体改版要整体重抽。叠加做法里，制度、规程这类文档可以借 OG-RAG 按审定的字段模板抽成事实记录，作为子文档写进同一个索引。它算是"让错有定义"的一种折中：专家只审结构，但填出来的值对不对、全不全，论文没有单独评估。引用与代码核对见 [[og-rag]]。

## 冲突与演进

- 2026-12-15：/extract-knowledge 收入 RAG 系列 02 的 OG-RAG 一节与 OG-RAG 论文笔记：新增 1 条（第四种改法与微软三条线）；"四环节定位"一条漂移复核确认。新建子页 [[og-rag]]，[[oa-rag]] 作为 [[agentic-rag]] 的变种建页。
- 2026-12-09：/extract-knowledge 收入 RAG 系列 01、02：新增 5 条（三个边界、与微调和长上下文的分工、三个前提、七种架构与 Hybrid、四环节定位与叠加），摘要补 RAG 总体定位一段。新建子页 [[agentic-rag]]、[[pike-rag]]（alias「PIKE-RAG」从 [[graphrag]] 移入）与方法 [[rag-staged-rollout]]；"路由比替换划算"记在方法页。
- 2026-12-06：GraphRAG 系列 01、02 建 [[graphrag]] 作本页子页（GraphRAG / LazyGraphRAG / PIKE-RAG 归口该页）；Fabric IQ 新版建 [[fabric-iq]]，"Fabric IQ 与 Foundry IQ 互补"一条里定义含义那一半的细节见该页。
- 2026-11-24：/revalidate——"Azure 企业级 LLM Wiki 架构"降级 0.5 → 0.4（图层产品选择变化、成本未核实）。
- 2026-11-24：/extract-knowledge 补抽 AgenticRAG 论文笔记（按书、论文、文章按同一标准提取的原则补抽偏薄内容），新增消融与落地建议、Azure 产品对照两条。
- 2026-11-16：完备性补抽 [[2026-05-28-AgenticRAG]]，新增 1 条 Claim。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2、待定 1

## 关联概念

- [[llm-wiki]] — `contrasts` LLM Wiki 是"编译式"知识而非"检索式"知识
- [[wiki-over-rag-for-personal-knowledge]] — `contrasts` 该决策从个人知识管理角度论证 Wiki 优于 RAG 的选型逻辑
- [[context-engineering]] — `part-of` RAG 是上下文供应链里"即时检索"那一段；agentic 检索里的 Summarize 就是上下文压缩
- [[graphrag]] — `part-of` 子项：在图上检索的一支（GraphRAG、LazyGraphRAG），为全局型、关联型问题设计
- [[agentic-rag]] — `part-of` 子项：只改查询环的一支（Router / Multi-Agent / 托管 agentic retrieval）
- [[pike-rag]] — `part-of` 子项：重做知识加工、为多跳精确答案设计的一支
- [[og-rag]] — `part-of` 子项：重做知识加工、由本体事先定结构、整组召回事实的一支
- [[fabric-iq]] — `part-of` 子项：企业 RAG 架构里"定义数据含义"的那一层

## 关联方法

- [[rag-staged-rollout]] — `part-of` 子项：问题分级、黄金集、按失效加部件、每步写明停下的条件

## 来源日记

- [[RAG系列01：基础RAG的三个前提]] — 三个边界、与微调和长上下文的分工、三个前提、七种架构
- [[RAG系列02：三种方案各改了哪一环]] — 四环节定位三种方案、叠加与路由；12-14 补 OG-RAG 作为第四种改法
- [[2026-12-14-OG-RAG]] — OG-RAG 与 GraphRAG、PIKE-RAG 的关系（详见 [[og-rag]]）

- [[GraphRAG系列01：GraphRAG的图和本体的图]] — GraphRAG 与本体不在同一层（详见 [[graphrag]]）
- [[2026-05-28-AgenticRAG]] — 把检索控制权交给模型：四工具迭代与消融
- [[qmd与Foundry-IQ的RAG能力对比]] — RAG 对比分析
- [[2026-04-12-周日]] — Azure 企业级 LLM Wiki 架构方案探索
