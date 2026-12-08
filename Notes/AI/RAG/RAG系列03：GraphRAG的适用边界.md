---
title: RAG 系列 03：GraphRAG 的适用边界
description: GraphRAG 为两类问题设计——整体在讲什么的全局型问题，和围绕某个实体的关联型问题；精确事实类问题不是它的主场，多跳基准上它的 EM 接近 0，回答是综述式的。它的索引由 LLM 抽实体关系、Leiden 社区检测和社区报告组成，抽取约占索引成本的 75%；Global 查询要对所选层级的每份报告调用一次模型。开源库已进入维护模式，Fast 索引和增量更新在库里，LazyGraphRAG 不在，Azure 上的 Solution Accelerator 已于 2025 年 5 月归档。落地的做法是先数清问题占比，再小语料试建，最后作为路由下的一条分支接入。
created: 2026-12-08
tags:
  - graphrag
  - rag
  - knowledge-graph
  - evaluation
  - agentic-rag
---

# RAG 系列 03：GraphRAG 的适用边界

[01 篇](RAG系列01：基础RAG的三个前提.md)说过，基础 RAG 的第一个前提是"答案在某一两段里"。GraphRAG 是唯一专门为打破这个前提而设计的方案。这篇讲清它能回答什么、怎么建、现在开源库是什么状态，以及我实测下来它的边界在哪。

## 两类问题需要图，一类不需要

"过去两年所有质量事件报告里，反复出现的根因有哪些？"这个问题的答案不在任何一段里，而在全部报告的归纳里。GraphRAG 论文把这类任务叫 query-focused summarization：答案要先读完全部资料、再归纳。它不是精度问题，是结构问题——无论 embedding 多好、K 设多大，Top-K 都只会落在少数几份报告上。

按这个思路，我把问题分成三类：

- **全局型**：这批资料整体在讲什么、主要主题、反复出现的模式。需要先把整个语料组织成层级结构，再按问题汇总，对应 GraphRAG 的 Global 查询。
- **关联型**：某个实体和哪些东西有关、它在不同文档里分别被怎么描述。需要围绕实体把关系、相关实体和原文片段聚到一起，对应 Local 查询和 DRIFT 查询。
- **精确事实型**：某个限量是多少、含某成分的产品里最早上市的是哪款。答案短而确定，用向量 RAG、Agentic RAG 或 PIKE-RAG 更合适。

多数企业知识库的问题日志里，精确事实型占大头，全局型是少数——但往往是管理层最想问的那几个。先看自己的日志里这三类各占多少，这决定了 GraphRAG 值不值得建。

## 建图：从文本单元到社区报告

GraphRAG 的索引流水线有六步：把文档切成文本单元；LLM 从每个单元里抽实体、关系和（可选的）claims；同一实体在多处的描述归并成一段；用 Leiden 算法做多层社区检测；LLM 为每个社区写一份报告；最后向量化。

产物是一组 Parquet 表：`documents`、`text_units`、`entities`、`relationships`、`communities`、`community_reports`，以及可选的 `covariates`（claims）。这就是"图"在磁盘上的样子，不神秘，可以直接打开检查。

成本集中在第二步。官方文档估计，**图抽取约占索引成本的 75%**。另一个要注意的是，这张图是从原文派生出来的：改一处原文，相关的实体描述、社区和报告都要重算，所以库里专门有增量更新的索引方法（standard-update、fast-update）。

## 看一眼真实的图

我用鲁迅《朝花夕拾》等散文跑过一次，得到 1,368 个节点、1,432 条关系，再用我自己做的 [graphrag-visualizer](https://github.com/huqianghui/graphrag-visualizer) 打开——直接上传 Parquet 文件就行，不用额外写脚本。搜"鲁迅"，能看到相关节点和关系列表：

![graphrag-visualizer 中搜索"鲁迅"得到的节点与关系|900](../../../asset/graphrag-visualizer-entity-trace-2026-12-08.jpg)

每条关系都带一段 LLM 写的描述和来源文本单元的 ID。回答里引用的 `[Data: Reports (81); Entities (728)]` 可以一路点回原文。这是 GraphRAG 相对"黑盒向量"的一个实际优势：关系描述可能写错，但来源文本是确定的，可以核对。这也是评测和纠错的入口。

同一张截图里还有一个值得注意的细节："鲁迅的父亲""鲁迅的母亲""鲁迅的书桌"都被抽成了独立实体，而"鲁迅的书桌"的类型是 GEO。开放抽取没有栏目约束，实体的粒度和类型由模型临场决定。这个问题在 [05 篇](RAG系列05：LLM抽取的知识怎么保证正确.md)展开。

## 四种查询模式

| 模式 | 怎么做 | 适合 | 成本 |
|---|---|---|---|
| Global | 对所选层级的全部社区报告做 map-reduce | 整体在讲什么、主要主题 | 高，层级越细越贵 |
| Local | 从问题里的实体出发，取相关实体、关系、claims、社区报告和原文片段 | 某个实体是什么、和什么有关 | 低到中 |
| DRIFT | Local 的加强版：先用社区报告扩大起点，再生成后续子问题逐步检索 | 既要广度又要细节的实体型问题 | 中到高，多轮 |
| Basic | 普通的 Top-K 向量检索 | 精确事实型；作为对照 | 最低 |

官方把 Basic 也放进来做对照，本身就说明它不认为 GraphRAG 能回答所有问题。

Global 能回答整体性问题，靠的是 map-reduce：

![GraphRAG Global 查询的 map-reduce 过程|900](../../../asset/graphrag-global-map-reduce-2026-12-08.svg)

Map 阶段对每份报告单独生成一个带相关性评分的部分答案，Reduce 阶段按评分筛选、汇总。它覆盖的是全部报告，而不是 Top-K 段，所以能回答"整体"。代价同样来自这里：每次 Global 查询都要为全部报告付一次模型调用的费用。社区层级越粗，报告越少，答案越笼统；层级越细，答案越具体，也越贵。它适合少量、高价值的问题，不适合高并发问答。

## 开源库的状态

这一节要如实说，因为不少人还把 GraphRAG 当成一个持续演进的产品。

[microsoft/graphrag](https://github.com/microsoft/graphrag) 的 README 开头写得很清楚：GraphRAG 是一个研究项目，"This project is largely in maintenance mode, and won't be accepting new PRs or implementing new features"，只会按需修 bug、更新依赖、处理 CVE。代码稳定、可用、MIT 协议，但不要指望它再长出新能力。

库里现在有的：索引方法 standard、fast 及各自的 update 版本；查询方法 local、global、drift、basic，以及根据对话历史生成候选问题的 question generation；还有 prompt tuning 工具。README 强烈建议按自己的数据调 prompt，开箱直接跑效果往往不好；也明确警告索引是一个昂贵的操作，要"start small"。

**Standard 和 Fast 索引的差别**在于把最贵的那一步换掉：

| | Standard | Fast |
|---|---|---|
| 实体抽取 | LLM 抽命名实体并写描述 | NLP 抽名词短语，没有描述 |
| 关系抽取 | LLM 描述每对实体的关系 | 同一文本单元内共现就算关系 |
| 社区报告 | 基于实体和关系描述由 LLM 生成 | 基于包含该名词短语的原文由 LLM 生成 |
| 特点 | 图保真度高，能用来探索；贵 | 便宜得多，图更噪；分块更小（50~100 token） |

官方建议是：需要高保真的实体和图探索，用 Standard；主要用 Global 回答总结类问题，Fast 的总结质量也不错，模型成本低得多。中文语料要特别小心——Fast 默认用 NLTK + 正则抽名词短语，文档明说主要适合英文，中文需要换 spaCy 的中文模型或者自己写抽取，先小规模验证。

**LazyGraphRAG 不在开源库里。** 它的思路是索引时不调用 LLM，把写报告推迟到查询时、只为被问到的社区做摘要。微软研究院的博客给出的数字是：索引成本与向量 RAG 相同，是完整 GraphRAG 的 0.1%；全局问题上答案质量与 Global Search 相当，查询成本低 700 多倍。但开源库的索引方法只有 standard 和 fast，LazyGraphRAG 是通过 Microsoft Discovery 提供的。它的评测量的是什么、作者自己说的"不是都该 lazy"，我在 [GraphRAG 系列 02](../../graph/GraphRAG系列02：LazyGraphRAG与本体先行.md) 里写过。我的建议是：主要诉求是"全局型问题 + 低成本"，先用开源库的 Fast 索引验证价值；LazyGraphRAG 作为平台能力跟踪，不要据此做架构承诺。

Azure 上的 [GraphRAG Solution Accelerator](https://github.com/Azure-Samples/graphrag-accelerator) 已于 2025 年 5 月 27 日归档，也不再是推荐的部署路径。现在 Azure 上常见的形态有三种：自建开源库，用 Azure OpenAI 做模型端点，Parquet 存 Blob，向量放 AI Search 或 Cosmos DB；用 Azure Database for PostgreSQL + Apache AGE 把图和向量放在同一个库里；或者不单独对外暴露，只作为 Agentic RAG 之下处理全局型问题的一个工具——这是我最推荐的方式。

## 实测：不是全面领先，而是在擅长的问题上领先

在一个客户案例里，我们对同一组真实问题分别用三套方案作答，用 LLM 打分。把所有问题混在一起评，GraphRAG 的上下文得分和对标准答案的得分都没有高于基线 RAG——因为问题集里大多数是精确事实型，不是它的主场。只把两类问题交给它——它擅长的全局型、关联型问题，以及基线 RAG 得分偏低的问题——两类都有一定提升。

公开基准指向同一个结论。[02 篇](RAG系列02：三种方案各改了哪一环.md)引过 PIKE-RAG 论文的数据：三个多跳基准上，GraphRAG Local 的 EM 是 0、0、0.6，F1 在 10 左右，而 GPT-4 判定的准确率并不低，HotpotQA 上还是最高的 89.0。论文作者分析了原因：GraphRAG 倾向于复述问题，并把图结构里的元信息一起写进回答，改 QA prompt 也压不住。

所以结论是**路由，不替换**。多语言 embedding、混合检索、重排器这些手段对精确型问题的收益，GraphRAG 给不了；它给的是别的方案给不了的整体视角。

## 全局型问题怎么评

精确型和关联型问题有标准答案，用 30~50 条黄金集加 LLM 判定就行。全局型问题没有唯一答案，GraphRAG 论文的做法是两两比较：同一个问题，GraphRAG 的回答和基线的回答并排交给 LLM 裁判，按全面性、多样性、赋能性（能否帮读者理解和判断）打分，再加一个直接性作为对照维度。企业里可以再加一道人工抽样。

参考答案也不必专门去写：季度报告、审计、合规总结里已有的结论，管理层复盘会上反复被问的整体性问题，都是现成的来源。

答案不好时，先看中间产物：实体有没有抽出来、关系对不对、社区报告有没有覆盖这个主题。对应的修法是 prompt tuning、调分块、调社区层级，而不是换模型。

## 三步，每步写明什么时候停

1. **数清问题**（1~2 周）：从查询日志和业务访谈里把问题按全局型、关联型、精确型打标，估计每类的量和答错的代价。全局 + 关联型不到一成、答错代价也不高，就不建图，用 Agentic RAG 加 PIKE 字段即可。
2. **小语料试建**（2~3 周）：选一个主题域，比如质量事件报告，Standard 和 Fast 各建一次；用可视化工具检查图的质量；对全局型问题做两两比较。比较结果不优于基线，或者图的质量差到要大量调 prompt，就停下，保留分析结论。
3. **作为路由分支接入**（3~4 周）：不单独上线，只作为路由下"全局型问题"的工具，只对路由过来的问题调用 Global，监控每问成本。实际路由到的问题太少、单问成本太高，就降级为按需生成的离线报告，不做在线问答。

第 1 步的产出——问题分类和占比——即使最后不建图也有用，它同时是 Agentic RAG 和 PIKE-RAG 选题的依据。下一篇讲 PIKE-RAG。

## 参考

- [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130)（arXiv 2404.16130，GraphRAG 论文）
- [microsoft/graphrag README](https://github.com/microsoft/graphrag)、[Indexing Methods](https://microsoft.github.io/graphrag/index/methods/)（GraphRAG 文档，75% 与 Fast 索引说明出自此页）
- [LazyGraphRAG: Setting a new standard for quality and cost](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)（Microsoft Research 博客）
- [PIKE-RAG](https://arxiv.org/abs/2501.11551)（arXiv 2501.11551，v4 表 4~7）
- [graphrag-visualizer](https://github.com/huqianghui/graphrag-visualizer)
- 相关文章：[GraphRAG 系列 01：GraphRAG 的图和本体的图](../../graph/GraphRAG系列01：GraphRAG的图和本体的图.md)、[GraphRAG 系列 02：LazyGraphRAG 与本体先行](../../graph/GraphRAG系列02：LazyGraphRAG与本体先行.md)
