---
title: "GraphRAG"
created: "2026-12-06"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - graphrag
  - rag
  - knowledge-graph
aliases:
  - "图增强检索"
  - "GraphRAG"
  - "LazyGraphRAG"
  - "PIKE-RAG"
  - "Graph RAG"
related:
  - "[[rag-architecture-comparison]]"
  - "[[graph-engineering]]"
  - "[[enterprise-ontology]]"
  - "[[fabric-iq]]"
  - "[[ontology-coverage-testing]]"
  - "[[personal-knowledge-compiler]]"
---

# GraphRAG（图增强检索）

## 摘要

GraphRAG 是在检索增强生成里引入"实体—关系图"的一类做法：用模型从文档里抽出实体和关系，在图上划分社区、生成社区报告，回答"这批文档讲了什么"这类全局问题。它和本体都用节点和边，但不在同一层——GraphRAG 的关系没有类型，含义全写在一段描述里，是"有内容没栏目"；本体规定类、关系类型和约束，是"有栏目没内容"。

同一坐标上还有两条变体：LazyGraphRAG 把理解全部推迟到查询时，索引不调用 LLM；PIKE-RAG 的重心不在实体关系图，而在多层异构图、用原子问题做索引和按知识拆解任务。三者按"理解发生在什么时候"可以排成一条光谱，另一端是本体先行——索引前由专家把结构定下来。

## Claims

### Claim: GraphRAG 的输出里实体有类型、关系没有类型——relationships 表只有 source、target、description 和 weight，一条边的含义全在那句描述里

- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：GraphRAG Outputs 文档 https://microsoft.github.io/graphrag/index/outputs/ ：entities 的 type 默认 organization / person / geo / event（可配置或自动调优），relationships 字段为 source、target、description、weight、combined_degree、text_unit_ids，"This is also the edge list for the graph"

> entities 表有 title、type、description（模型对该实体全部描述的汇总）和出现次数、度数。另有一张可选的 covariates 表抽取带类型的论断，但文档说它主要用来识别欺诈这类恶意行为，"not useful for all datasets"。GraphRAG 的目标是检索和生成摘要：在图上划分社区，再让模型给每个社区写报告，回答全局主题类问题。

### Claim: 本体与 GraphRAG 的图是"有栏目没内容"与"有内容没栏目"——知识图谱领域本有类型层与事实层之分（TBox / ABox），GraphRAG 为省掉专家建模有意把 schema 做弱

- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> "本体是骨架、GraphRAG 是血肉"的比喻经不起追问：GraphRAG 里根本没有 schema。更准确的类比是：本体像登记表的栏目设计（有哪几栏、每栏填什么、哪些必填），本身不含任何一台具体设备；GraphRAG 的图像一堆手写便条，信息多但格式不统一，两张便条说的是不是同一件事、同一种关系，机器判断不了。Wikidata 的每个关系有编号和定义（P31 = "是……的一个实例"），图数据库的节点标签与关系类型也是一层轻量 schema——GraphRAG 只给实体类型列表、关系用文字描述，是有意的取舍而不是领域常态。

### Claim: PIKE-RAG 的核心不是实体关系图，而是多层异构图、用原子问题做索引和按知识拆解任务；问题按难度分 L1~L4，同一个问题属于哪一类会随知识库里有什么而变

- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.75
- **状态**：active
- **证据类型**：实验论文
- **复核**：2026-12-06 确认——依据：arXiv 2501.11551v4 全文 Table 4~6：各数据集 dev 集随机抽 500 题，全部用 GPT-4（1106-Preview），GPT-4 判断正确性（抽样人工核对一致）；准确率 PIKE-RAG 87.60 / 82.00 / 59.60，GraphRAG Local 89.00 / 71.20 / 49.80；GraphRAG Local 的 EM 为 0.00 / 0.00 / 0.60

> 多层异构图分三层：信息来源层（文档引用）、语料层（章节与切块，表格和图片由模型写成描述后也作为切块）、提炼知识层（知识图谱、原子知识、表格知识——只有"按指定类型和关系抽实体对"的表格知识接近"按栏目填"）。知识原子化是让模型为每个切块生成尽可能多的可被它回答的问题，用问题做索引；复杂问题拆成原子问题，每步看知识库里能匹配上什么再决定下一步。题目分事实类、跨来源连接推理、预测、创造四类，对应 L1~L4，知识库构建算 L0；有现成的产品—获批日期表时"有多少个"是事实题，没有时就要先找全、逐个判断再计数。在 HotpotQA、2WikiMultiHopQA、MuSiQue 上，最简单的 HotpotQA 两者接近，越难差距越大；GraphRAG 的回答常重复问题、夹带图元信息，所以 EM 几乎为 0 而 GPT-4 判分并不低。对接本体的启发：PIKE-RAG 没有用本体，专业性来自问题分级和任务拆解，表格知识那一格正是本体能插进去的位置。

### Claim: LazyGraphRAG 把理解全部推迟到查询时——索引只用 NLP 抽名词短语、按共现连边并划分社区，不调用 LLM；索引成本与向量 RAG 相同，是完整 GraphRAG 的 0.1%

- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：Microsoft Research 博客 https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/ ："LazyGraphRAG data indexing costs are identical to vector RAG and 0.1% of the costs of full GraphRAG"；相关性测试预算 500、用更强模型时查询成本为 GraphRAG 全局搜索 C2 的 4%。数字为厂商博客自述，非同行评审

> 查询时先让 LLM 把问题拆成三到五个子问题，按向量相似度给文本块和社区排序，再让便宜的模型逐句判断相关性，必要时深入子社区，直到用完"相关性测试预算"；预算越大质量越高、成本越高。它连实体和关系类型都没有，只有名词短语和"一起出现过"。Microsoft Discovery 的知识库索引就建在 LazyGraphRAG 上。按"理解发生在什么时候"排成光谱：LazyGraphRAG 在查询时理解，GraphRAG 在索引时让模型自己理解，本体先行在索引前由专家定结构、索引时让模型按结构填。

### Claim: LazyGraphRAG 的"全面胜出"量的是全面性、多样性、对读者的帮助，由 LLM 两两打分，不衡量事实准确率——不能直接搬到要求答案准确的专业场景

- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：同一博客：数据 5,590 篇美联社新闻，100 道合成题（局部、全局各 50），指标 Comprehensiveness、Diversity、Empowerment，"an LLM used to compare pairs of answers head-to-head on each metric"

> 新闻摘要类问题看重覆盖面，这样评没有问题；"这台设备该怎么处置""这类故障的根因是什么"看重的是对不对，评测里没有专家写的标准答案，也没有事实准确率这一项。

### Claim: 作者自己说"不是所有图增强 RAG 都该 lazy"，三条理由是判断而非实验结论；第三条"为查询预先抽取论断和主题"的前提是先知道哪些值得抽，专家本体恰好给出这个答案

- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.45
- **状态**：active
- **证据类型**：理论

> 博客原文三条：实体、关系与社区摘要组成的索引有问答以外的价值（可当报告阅读分享）；这种索引配上 Lazy 式查询，"is likely to achieve better results than LazyGraphRAG alone"；专门为 Lazy 式查询设计的新索引（"pre-emptive claim and topic extraction"）"is likely to achieve the best possible results"。用词是 we believe / likely to。对应到本体先行：按本体填好的图本身是可浏览、可审核的资产；"本体约束抽取 + 查询时按需深入"可以组合；要抽哪些论断，在客户场景里就是专家定义过的那些关系。最后这一步是文章作者的推论，原文没有提本体，置信度据此压低。

### Claim: 把本体与 GraphRAG 接起来难在六处——类型漂移、实体对不齐、粒度不一致、没有标准答案、本体一改就要重抽、不是所有问题都需要图

- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.55
- **状态**：active
- **证据类型**：理论

> 同一种关系模型这次写"隶属于"、下次写"归属"，实体类型被临时造出来，文档越多图越乱；同一台设备有编号、简称和口语叫法，抽取结果没挂到主数据的标准 ID 上；专家按业务逻辑划分（故障模式 → 原因 → 处置），模型按谁和谁一起出现连边；本体里的约束本可当校验规则，没用上；GraphRAG 索引本就贵（GraphRAG-Bench 全局查询每次 33 万多 token，转引自 [[graph-engineering]] 的来源文章）；简单事实查询上图方法不比向量检索好。方向是让抽取按本体的栏目填：实体类型从本体的类里选、关系从关系类型里选，填不进去的进候选池交专家判断要不要加栏目。

### Claim: 本体先行与 LazyGraphRAG 按问题类型分工——核心业务文档按本体约束抽取、与结构化数据共用 ID，其余走 Lazy 或向量检索，Agent 先读本体再决定走哪条路；"核心"按三条判断划定，不按比例

- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.4
- **状态**：active
- **证据类型**：理论

> 三条判断：问的是业务里定义清楚的对象、答案要准确可追溯、同类问题会反复问，三条都满足才值得付按块调用 LLM 抽取的成本（这部分和标准 GraphRAG 同一量级，正是 Lazy 要避开的）。做法：不先建完整本体，从要回答的那批问题倒推子领域；设"候选"类给装不下的内容留出口、定期交专家审；填充是流水线（约束抽取 → 挂标准 ID → 按约束校验 → 低置信交人审 → 写入并绑定），最费功夫的是挂 ID；图已按本体分好类型时社区摘要不一定需要。边界从高频、高要求的那一小批问题倒推，再看线上哪类问题在 Lazy 那边反复答不准、又满足三条，就把对应文档挪过来。验证并排比四组：开放式 GraphRAG、LazyGraphRAG、本体约束抽取、本体约束抽取加一轮专家审核回流，用同一批专家题比准确率和成本，并按 [[ontology-coverage-testing]] 统计关系路径覆盖。目前只有推论、没有实测。

## 冲突与演进

- 2026-12-06：/extract-knowledge 建页（GraphRAG 系列 01、02）。structural-gaps 第 1 节 `graphrag` 名词缺口（3 篇）。LazyGraphRAG（3 篇提到）、PIKE-RAG（2 篇）作本页 Claim 与 alias，不单独建页。PIKE-RAG、LazyGraphRAG、GraphRAG Outputs 三处数字与原文逐项核对一致。

## 关联概念

- [[rag-architecture-comparison]] — `part-of` RAG 架构里"在图上检索"的那一支，与向量 RAG、AgenticRAG 并列
- [[graph-engineering]] — `implements` graph engineering 含义③（知识图）最常见的工程形态
- [[enterprise-ontology]] — `contrasts` 有内容没栏目 vs 有栏目没内容；接起来的方向是让抽取按本体的栏目填
- [[personal-knowledge-compiler]] — `contrasts` 模型抽取、关系无类型的图 vs 自己写出来、九类关系各带描述的 wiki 图

## 关联方法

- [[ontology-coverage-testing]] — `uses` 四组对比按关系路径统计覆盖，免得平均分好看只是因为题目没走到难的分支

## 来源日记

- [[GraphRAG系列01：GraphRAG的图和本体的图]] — 输出表无关系类型、栏目与便条、TBox / ABox、PIKE-RAG 全文要点与数字、接起来的六个难点
- [[GraphRAG系列02：LazyGraphRAG与本体先行]] — LazyGraphRAG 机制与成本、评测指标的适用范围、"不是都该 lazy"三条、本体先行做法与按问题分工
- [[2026-12-03-周四]] — GraphRAG 系列 01、02 成文（追踪任务"对比 graphrag 和 ontology"下的 ✅ 行）
