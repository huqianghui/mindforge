---
title: GraphRAG 系列 02：LazyGraphRAG 与本体先行
description: Microsoft Discovery 的知识库用 LazyGraphRAG 建索引，它的思路和本体先行正好相反。它在索引时不调用 LLM，只用 NLP 抽名词短语、按共现连边，把理解全部推迟到查询时，索引成本和向量 RAG 一样。它的评测比的是全面性、多样性等由 LLM 两两打分的指标，不衡量事实准确率。作者自己给了三条"不是都该 lazy"的理由，第三条"为查询预先抽取论断和主题"正好是本体能回答的问题。本体先行是可行的路，但要和 Lazy 按问题类型分工。
created: 2026-12-03
tags:
  - graphrag
  - lazygraphrag
  - ontology
  - microsoft-discovery
  - rag
  - knowledge-graph
---

# GraphRAG 系列 02：LazyGraphRAG 与本体先行

[上一篇](GraphRAG系列01：GraphRAG的图和本体的图.md)的结论是：GraphRAG 的图有内容没栏目，本体有栏目没内容。如果要用 GraphRAG，很自然的一条路是**先建本体，再让模型按本体去填**。

可微软自己的 Microsoft Discovery 平台走的是另一个方向。它的文档在讲知识库索引时写得很清楚：索引会经过文本提取、切块、向量化，然后"builds the LazyGraphRAG search index"。LazyGraphRAG 和"本体先行"，正好处在光谱的两端。

## LazyGraphRAG：把理解推迟到查询时

微软研究院的博客用一张表对比了 GraphRAG 和 LazyGraphRAG：

- **GraphRAG 建索引**：用 LLM 抽取并描述实体和关系，再用 LLM 汇总每个实体、每条关系的全部描述，最后用图统计划分社区；之后还要用 LLM 给每个社区写摘要。
- **LazyGraphRAG 建索引**：用 NLP 抽名词短语作为"概念"，按它们一起出现的关系连边，再用图统计划分社区。**不写摘要**，"defers all LLM use until query time"。

它连"实体""关系类型"都没有，只有名词短语和"一起出现过"。到了查询时，它先让 LLM 把问题拆成三到五个子问题，按向量相似度给文本块和社区排序，再让一个便宜的模型逐句判断相关性，必要时深入到子社区，直到用完一个叫"相关性测试预算"的额度。预算越大，质量越高，成本也越高。

博客给的成本数字是：索引成本和向量 RAG 相同，是完整 GraphRAG 的 0.1%；在相关性测试预算为 500 时，查询成本是 GraphRAG 全局搜索（社区层级 C2）的 4%。

![理解发生在什么时候|900](../../asset/lazygraphrag-ontology-spectrum-2026-12-03.svg)

这是两种不同的理念。LazyGraphRAG 是**索引时什么都不预先理解，等有了问题再按需理解**；本体先行是**索引前就由专家把结构定下来，索引时让模型按结构去填**。GraphRAG 在中间：索引时让模型自己去理解。

## 它的评测量的是什么

博客说 LazyGraphRAG 在各种对比里全面胜出。看评测设计，有一个细节对专业场景很重要：

- 数据是 5,590 篇美联社新闻；
- 问题是 100 道合成题，局部、全局各 50 道；
- 指标是**全面性、多样性、对读者的帮助**（原文 Comprehensiveness、Diversity、Empowerment），由 LLM 对两个答案逐项比较打分。

它没有衡量**事实准不准**，也没有用专家写的标准答案。新闻摘要类问题看重的是覆盖面，这样评没有问题；但客户那种"这台设备该怎么处置""这类故障的根因是什么"的问题，看重的是对不对。所以"Lazy 全面胜出"不能直接搬到要求准确的专业场景里。

## 作者自己说"不是都该 lazy"

博客结尾问了一句"Does this mean that all graph-enabled RAG should be lazy?"，回答是"We believe the answer is no"，理由有三条：

1. 实体、关系和社区摘要组成的索引，本身就有问答以外的价值，比如可以作为报告来阅读和分享；
2. 这样的索引配上 LazyGraphRAG 式的查询方法，效果很可能好于只用 LazyGraphRAG；
3. 专门为 Lazy 式查询设计的新型索引，比如**预先抽取论断和主题**（pre-emptive claim and topic extraction），很可能达到最好的效果。

这三条是作者的判断和研究方向，不是实验结论。原文用的是"we believe""likely to"，结尾说"We will be exploring these directions"。

放到本体先行上看，三条都有对应。第 1 条：按本体填好的图本身就是资产，专家可以浏览、审核、纠错，报表和应用也能直接用，而 Lazy 的索引离开查询就没有用处。第 2 条：前期准备会提升质量，"本体约束抽取 + 查询时按需深入"可以组合起来，不必二选一。第 3 条最关键：预先抽取论断和主题有一个前提，得先知道哪些论断、哪些主题值得抽。通用场景里这只能靠模型猜，**客户的专家本体恰好给出了答案**：要抽的就是"故障发生于设备""部件兼容设备"这些专家定义过的关系。这是我的推论，原文没有提到本体。

## 本体先行是一条可行的路

先建本体再填充，是知识图谱领域的传统做法。它适合这样的问题：

- 问的是业务里定义清楚的东西：设备、故障、部件、客户、合同；
- 答案要准确、可追溯，要能和结构化数据对得上；
- 同类问题会反复问，前期投入能摊薄。

做的时候有几处要注意：

**不要先建完整的本体。** 从客户已有的专家沉淀出发，只取要回答的那批问题涉及的子领域，用问题倒推需要哪些类和关系。

**给装不下的内容留出口。** 本体是封闭的，文档里一定有它没覆盖的内容。抽取时设"候选"类，定期交给专家审核，决定要不要加进本体。这样专家定的结构不会把新知识挡在门外，模型反而能帮专家发现盲区。

**填充是一条流水线，不是一次抽取。** 按本体约束抽取，实体挂到标准 ID，按约束校验，低置信度的交人审核，最后写入并绑定到本体。最费功夫的往往是挂 ID 这一步。

**社区摘要不一定需要。** 图已经按本体分好类型的话，检索可以直接沿本体的关系走，再配上原文片段。社区摘要是为没有结构的图准备的。

**成本不会消失。** 按块调用 LLM 抽取的成本还在，和标准 GraphRAG 是一个量级，这正是 LazyGraphRAG 要避开的部分。所以本体先行只用在值得投入的那批文档上。

## 按问题类型分工

两种做法不必二选一。更合理的分工是：

- **核心业务文档**按本体抽取、填充，和结构化数据共用一套 ID，回答要求准确的问题；
- **其余大量文档**走 LazyGraphRAG 或向量检索，回答探索性、主题性的问题，以及本体还没覆盖到的新领域；
- **Agent 先读本体**，判断问题属于哪一类，再决定走哪条路。

这里只有两层，没有第三层："核心业务文档"本身就是走本体约束抽取、填充进本体的那一批，其余的走 LazyGraphRAG。哪些文档算核心，我给不出一个比例或阈值，用的是上一节那三条判断：问的是业务里定义清楚的对象、答案要准确可追溯、同类问题会反复问。三条都满足的才值得付按块抽取的成本。实际划线时，从高频、高要求的那一小批问题倒推它们用到的文档，先把这批放进本体那一侧；其余默认走 LazyGraphRAG。之后看线上的问题分布：哪类问题在 LazyGraphRAG 那边反复答不准，又满足那三条，就把对应文档挪过来。边界是靠下面的对照测试和线上记录一点点定下来的，不是一开始就能算出来。

验证时可以并排比四组：开放式 GraphRAG、LazyGraphRAG、本体约束抽取、本体约束抽取加一轮专家审核回流。用同一批专家写的题目，比准确率和成本，再按 [Ontology 系列 02](../Ontology/Ontology系列02：本体能翻译成多少SQL.md) 说的办法，按关系路径统计覆盖率，免得平均分好看只是因为题目没走到难的分支。本体那一侧在 Fabric IQ 上能做到什么、做不到什么，见 [Ontology 系列 03](../Ontology/Ontology系列03：Fabric-IQ新版本体做什么、不做什么.md)。

## 参考

- [LazyGraphRAG: Setting a new standard for quality and cost](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)（Microsoft Research 博客，2024-11，2025-06 补充 Discovery 集成说明）
- [Create Bookshelf and index a Knowledge base for Microsoft Discovery](https://learn.microsoft.com/en-us/azure/microsoft-discovery/how-to-index-bookshelf-knowledgebase)（Microsoft Discovery 文档）
- [GraphRAG Outputs](https://microsoft.github.io/graphrag/index/outputs/)（GraphRAG 文档）
- 相关文章：[Graph Engineering 的三重含义](../AI/Graph-Engineering/Graph-Engineering的三重含义.md)
