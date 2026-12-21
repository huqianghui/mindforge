---
title: "GraphRAG"
created: "2026-12-06"
updated: "2026-12-15"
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
  - "Graph RAG"
related:
  - "[[pike-rag]]"
  - "[[agentic-rag]]"
  - "[[rag-staged-rollout]]"
  - "[[rag-architecture-comparison]]"
  - "[[og-rag]]"
  - "[[graph-engineering]]"
  - "[[enterprise-ontology]]"
  - "[[fabric-iq]]"
  - "[[ontology-coverage-testing]]"
  - "[[personal-knowledge-compiler]]"
---

# GraphRAG（图增强检索）

## 摘要

GraphRAG 是在检索增强生成里引入"实体—关系图"的一类做法：用模型从文档里抽出实体和关系，在图上划分社区、生成社区报告，回答"这批文档讲了什么"这类全局问题。它和本体都用节点和边，但不在同一层——GraphRAG 的关系没有类型，含义全写在一段描述里，是"有内容没栏目"；本体规定类、关系类型和约束，是"有栏目没内容"。

同一坐标上还有两条变体：LazyGraphRAG 把理解全部推迟到查询时，索引不调用 LLM；PIKE-RAG 的重心不在实体关系图，而在多层异构图、用原子问题做索引和按知识拆解任务（2026-12-09 起另建 [[pike-rag]]）。三者按"理解发生在什么时候"可以排成一条光谱，另一端是本体先行——索引前由专家把结构定下来。

它为两类问题设计：整体在讲什么的全局型问题，和围绕某个实体的关联型问题；精确事实型问题不是它的主场，回答是综述式的。开源库已进入维护模式，落地的做法是先数清问题占比、小语料试建，再作为路由下的一条分支接入（见 [[rag-staged-rollout]]）。

## Claims

### Claim: GraphRAG 的输出里实体有类型、关系没有类型——relationships 表只有 source、target、description 和 weight，一条边的含义全在那句描述里
- **ID**：graphrag-c01
- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：GraphRAG Outputs 文档 https://microsoft.github.io/graphrag/index/outputs/ ：entities 的 type 默认 organization / person / geo / event（可配置或自动调优），relationships 字段为 source、target、description、weight、combined_degree、text_unit_ids，"This is also the edge list for the graph"

> entities 表有 title、type、description（模型对该实体全部描述的汇总）和出现次数、度数。另有一张可选的 covariates 表抽取带类型的论断，但文档说它主要用来识别欺诈这类恶意行为，"not useful for all datasets"。GraphRAG 的目标是检索和生成摘要：在图上划分社区，再让模型给每个社区写报告，回答全局主题类问题。

### Claim: 本体与 GraphRAG 的图是"有栏目没内容"与"有内容没栏目"——知识图谱领域本有类型层与事实层之分（TBox / ABox），GraphRAG 为省掉专家建模有意把 schema 做弱
- **ID**：graphrag-c02
- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> "本体是骨架、GraphRAG 是血肉"的比喻经不起追问：GraphRAG 里根本没有 schema。更准确的类比是：本体像登记表的栏目设计（有哪几栏、每栏填什么、哪些必填），本身不含任何一台具体设备；GraphRAG 的图像一堆手写便条，信息多但格式不统一，两张便条说的是不是同一件事、同一种关系，机器判断不了。Wikidata 的每个关系有编号和定义（P31 = "是……的一个实例"），图数据库的节点标签与关系类型也是一层轻量 schema——GraphRAG 只给实体类型列表、关系用文字描述，是有意的取舍而不是领域常态。

### Claim: PIKE-RAG 的核心不是实体关系图，而是多层异构图、用原子问题做索引和按知识拆解任务；问题按难度分 L1~L4，同一个问题属于哪一类会随知识库里有什么而变
- **ID**：graphrag-c03
- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.75
- **状态**：active
- **证据类型**：实验论文
- **复核**：2026-12-06 确认——依据：arXiv 2501.11551v4 全文 Table 4~6：各数据集 dev 集随机抽 500 题，全部用 GPT-4（1106-Preview），GPT-4 判断正确性（抽样人工核对一致）；准确率 PIKE-RAG 87.60 / 82.00 / 59.60，GraphRAG Local 89.00 / 71.20 / 49.80；GraphRAG Local 的 EM 为 0.00 / 0.00 / 0.60

> 多层异构图分三层：信息来源层（文档引用）、语料层（章节与切块，表格和图片由模型写成描述后也作为切块）、提炼知识层（知识图谱、原子知识、表格知识——只有"按指定类型和关系抽实体对"的表格知识接近"按栏目填"）。知识原子化是让模型为每个切块生成尽可能多的可被它回答的问题，用问题做索引；复杂问题拆成原子问题，每步看知识库里能匹配上什么再决定下一步。题目分事实类、跨来源连接推理、预测、创造四类，对应 L1~L4，知识库构建算 L0；有现成的产品—获批日期表时"有多少个"是事实题，没有时就要先找全、逐个判断再计数。在 HotpotQA、2WikiMultiHopQA、MuSiQue 上，最简单的 HotpotQA 两者接近，越难差距越大；GraphRAG 的回答常重复问题、夹带图元信息，所以 EM 几乎为 0 而 GPT-4 判分并不低。对接本体的启发：PIKE-RAG 没有用本体，专业性来自问题分级和任务拆解，表格知识那一格正是本体能插进去的位置。

### Claim: LazyGraphRAG 把理解全部推迟到查询时——索引只用 NLP 抽名词短语、按共现连边并划分社区，不调用 LLM；索引成本与向量 RAG 相同，是完整 GraphRAG 的 0.1%
- **ID**：graphrag-c04
- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：Microsoft Research 博客 https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/ ："LazyGraphRAG data indexing costs are identical to vector RAG and 0.1% of the costs of full GraphRAG"；相关性测试预算 500、用更强模型时查询成本为 GraphRAG 全局搜索 C2 的 4%。数字为厂商博客自述，非同行评审

> 查询时先让 LLM 把问题拆成三到五个子问题，按向量相似度给文本块和社区排序，再让便宜的模型逐句判断相关性，必要时深入子社区，直到用完"相关性测试预算"；预算越大质量越高、成本越高。它连实体和关系类型都没有，只有名词短语和"一起出现过"。Microsoft Discovery 的知识库索引就建在 LazyGraphRAG 上。按"理解发生在什么时候"排成光谱：LazyGraphRAG 在查询时理解，GraphRAG 在索引时让模型自己理解，本体先行在索引前由专家定结构、索引时让模型按结构填。

### Claim: LazyGraphRAG 的"全面胜出"量的是全面性、多样性、对读者的帮助，由 LLM 两两打分，不衡量事实准确率——不能直接搬到要求答案准确的专业场景
- **ID**：graphrag-c05
- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：同一博客：数据 5,590 篇美联社新闻，100 道合成题（局部、全局各 50），指标 Comprehensiveness、Diversity、Empowerment，"an LLM used to compare pairs of answers head-to-head on each metric"

> 新闻摘要类问题看重覆盖面，这样评没有问题；"这台设备该怎么处置""这类故障的根因是什么"看重的是对不对，评测里没有专家写的标准答案，也没有事实准确率这一项。

### Claim: 作者自己说"不是所有图增强 RAG 都该 lazy"，三条理由是判断而非实验结论；第三条"为查询预先抽取论断和主题"的前提是先知道哪些值得抽，专家本体恰好给出这个答案
- **ID**：graphrag-c06
- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.45
- **状态**：active
- **证据类型**：理论

> 博客原文三条：实体、关系与社区摘要组成的索引有问答以外的价值（可当报告阅读分享）；这种索引配上 Lazy 式查询，"is likely to achieve better results than LazyGraphRAG alone"；专门为 Lazy 式查询设计的新索引（"pre-emptive claim and topic extraction"）"is likely to achieve the best possible results"。用词是 we believe / likely to。对应到本体先行：按本体填好的图本身是可浏览、可审核的资产；"本体约束抽取 + 查询时按需深入"可以组合；要抽哪些论断，在客户场景里就是专家定义过的那些关系。最后这一步是文章作者的推论，原文没有提本体，置信度据此压低。

### Claim: 把本体与 GraphRAG 接起来难在六处——类型漂移、实体对不齐、粒度不一致、没有标准答案、本体一改就要重抽、不是所有问题都需要图
- **ID**：graphrag-c07
- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.55
- **状态**：active
- **证据类型**：理论

> 同一种关系模型这次写"隶属于"、下次写"归属"，实体类型被临时造出来，文档越多图越乱；同一台设备有编号、简称和口语叫法，抽取结果没挂到主数据的标准 ID 上；专家按业务逻辑划分（故障模式 → 原因 → 处置），模型按谁和谁一起出现连边；本体里的约束本可当校验规则，没用上；GraphRAG 索引本就贵（GraphRAG-Bench 全局查询每次 33 万多 token，转引自 [[graph-engineering]] 的来源文章）；简单事实查询上图方法不比向量检索好。方向是让抽取按本体的栏目填：实体类型从本体的类里选、关系从关系类型里选，填不进去的进候选池交专家判断要不要加栏目。

### Claim: 本体先行与 LazyGraphRAG 按问题类型分工——核心业务文档按本体约束抽取、与结构化数据共用 ID，其余走 Lazy 或向量检索，Agent 先读本体再决定走哪条路；"核心"按三条判断划定，不按比例
- **ID**：graphrag-c08
- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.4
- **状态**：active
- **证据类型**：理论

> 三条判断：问的是业务里定义清楚的对象、答案要准确可追溯、同类问题会反复问，三条都满足才值得付按块调用 LLM 抽取的成本（这部分和标准 GraphRAG 同一量级，正是 Lazy 要避开的）。做法：不先建完整本体，从要回答的那批问题倒推子领域；设"候选"类给装不下的内容留出口、定期交专家审；填充是流水线（约束抽取 → 挂标准 ID → 按约束校验 → 低置信交人审 → 写入并绑定），最费功夫的是挂 ID；图已按本体分好类型时社区摘要不一定需要。边界从高频、高要求的那一小批问题倒推，再看线上哪类问题在 Lazy 那边反复答不准、又满足三条，就把对应文档挪过来。验证并排比四组：开放式 GraphRAG、LazyGraphRAG、本体约束抽取、本体约束抽取加一轮专家审核回流，用同一批专家题比准确率和成本，并按 [[ontology-coverage-testing]] 统计关系路径覆盖。目前只有推论、没有实测。

### Claim: 问题分三类，只有两类需要图——全局型（整体在讲什么、反复出现的模式，对应 Global）、关联型（某个实体和哪些有关，对应 Local / DRIFT）；精确事实型交给向量 RAG、Agentic RAG 或 PIKE-RAG
- **ID**：graphrag-c09
- **来源**：[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> 全局型就是 GraphRAG 论文说的 query-focused summarization：答案要先读完全部资料再归纳，是结构问题不是精度问题。多数企业知识库的问题日志里精确事实型占大头，全局型是少数，但往往是管理层最想问的。先看自己日志里三类各占多少，决定值不值得建图。

### Claim: 索引六步——切文本单元、LLM 抽实体关系（可选 claims）、同实体描述归并、Leiden 多层社区检测、LLM 写社区报告、向量化；产物是一组可直接打开检查的 Parquet 表，图抽取约占索引成本的 75%
- **ID**：graphrag-c10
- **来源**：[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-09 核对一致——依据：GraphRAG Indexing Methods 文档 https://microsoft.github.io/graphrag/index/methods/ ："We estimate graph extraction to constitute roughly 75% of indexing cost"；CLI 文档 `-m, --method <standard|fast|standard-update|fast-update>`

> 表：documents、text_units、entities、relationships、communities、community_reports，以及可选的 covariates（claims）。图是从原文派生的：改一处原文，相关的实体描述、社区和报告都要重算，所以库里有 standard-update、fast-update 增量方法。

### Claim: 四种查询模式——Global 对所选层级全部社区报告做 map-reduce、每份报告一次模型调用，层级越细越具体也越贵，适合少量高价值问题而非高并发；Local 从实体取邻域；DRIFT 先用社区报告扩大起点再逐步追问；Basic 是普通 Top-K，官方放进来作对照
- **ID**：graphrag-c11
- **来源**：[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务

> Map 阶段对每份报告生成带相关性评分的部分答案，Reduce 按评分筛选汇总——覆盖全部报告而不是 Top-K 段，所以能回答"整体"。"官方把 Basic 也放进来做对照，本身就说明它不认为 GraphRAG 能回答所有问题。"

### Claim: 开源库现状——microsoft/graphrag 已"largely in maintenance mode"、不再加新功能；Fast 索引用 NLP 名词短语与同块共现替代 LLM 抽取，默认 NLTK 主要适合英文；LazyGraphRAG 不在开源库、经 Microsoft Discovery 提供；Azure 上的 Solution Accelerator 2025-05-27 归档
- **ID**：graphrag-c12
- **来源**：[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-09 核对一致——依据：microsoft/graphrag README（"This project is largely in maintenance mode, and won't be accepting new PRs or implementing new features"，"start small"）；Indexing Methods 文档（Fast 为 NLP 名词短语、同文本单元共现成边、分块 50~100 token，"NLTK + regular expressions … primarily suitable for English"）；Azure-Samples/graphrag-accelerator 页面 "archived by the owner on May 27, 2025"；LazyGraphRAG 博客 "more than 700 times lower query cost"（与 Global Search 质量相当的设置下）

> Standard 与 Fast 的选择：要高保真实体和图探索用 Standard；主要用 Global 回答总结类问题，Fast 的总结质量也不错、模型成本低得多。中文语料要换 spaCy 中文模型或自写抽取，先小规模验证。作者建议：要"全局型 + 低成本"先用开源 Fast 验证价值，LazyGraphRAG 作为平台能力跟踪、不据此做架构承诺。Azure 上常见三种形态：自建开源库（Azure OpenAI + Blob 存 Parquet + AI Search 或 Cosmos DB 存向量）、PostgreSQL + Apache AGE 图与向量同库、只作 Agentic RAG 之下处理全局型问题的一个工具（作者最推荐）。与 [[pike-rag]] 仓库已归档同一处境。

### Claim: 精确事实型问题不是 GraphRAG 的主场——它"答到了"但回答是一段综述，倾向复述问题、夹带图元信息，改 QA prompt 也压不住；要确定答案时是缺点，要"帮我理解这批资料"时是优点
- **ID**：graphrag-c13
- **来源**：[[RAG系列02：三种方案各改了哪一环]]、[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-15
- **置信度**：0.75
- **状态**：active
- **证据类型**：实验论文
- **漂移复核**：2026-12-15 确认——来源文章 12-14 只加了 OG-RAG 一节、对照表一列和叠加段一句（规则型文档按审定的字段模板抽成事实记录），本条内容不受影响

> 数字与上方 PIKE-RAG 一条同源（arXiv 2501.11551v4 表 4~6，2026-12-06 已核对）：GraphRAG Local EM 0 / 0 / 0.6、F1 10 左右，GPT-4 判准确率 HotpotQA 89.0 反而最高。论文表 7 的例子：问 Alsa Mall 和 Spencer Plaza 在哪个国家，标准答案 India，GraphRAG 回答"两者都位于印度金奈"并跟一串社区、实体、关系编号。一个客户案例里混评不优于基线、只路由擅长问题才提升，见 [[rag-staged-rollout]]。

### Claim: 全局型问题没有唯一答案，按全面性、多样性、赋能性（加直接性作对照）由 LLM 两两比较，企业里再加人工抽样；答案不好先看中间产物，修法是 prompt tuning、调分块、调社区层级，而不是换模型
- **ID**：graphrag-c14
- **来源**：[[RAG系列03：GraphRAG的适用边界]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论

> 两两比较的维度出自 GraphRAG 论文（arXiv 2404.16130）。参考答案不必专门写：季度报告、审计、合规总结里已有的结论，管理层复盘会上反复被问的整体性问题都是现成来源。中间产物看三处：实体有没有抽出来、关系对不对、社区报告有没有覆盖这个主题。README 也强调按自己的数据调 prompt，开箱直接跑效果往往不好。两两比较只衡量全面性一类，不测事实准确率，见上方 LazyGraphRAG 评测一条。

### Claim: 每条关系带来源文本单元 ID、回答引用能一路点回原文——这保证了"有据"，却挡不住开放抽取的粒度与类型漂移：鲁迅散文实测 1,368 节点、1,432 条关系，"鲁迅的父亲""鲁迅的书桌"被抽成独立实体，书桌类型是 GEO
- **ID**：graphrag-c15
- **来源**：[[RAG系列03：GraphRAG的适用边界]]、[[RAG系列05：LLM抽取的知识怎么保证正确]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验

> 用自建的 graphrag-visualizer 直接上传 Parquet 查看。关系描述可能写错，但来源文本确定、可核对，这是评测和纠错的入口，也是相对"黑盒向量"的实际优势。没有栏目约束，实体粒度和类型由模型临场决定——"父亲"该是人物实体加一条父子关系，还是"鲁迅的父亲"这样一个实体？没有栏目，连"错"的定义都没有（见 [[enterprise-ontology]] 里正确性五层一条）。

## 冲突与演进

- 2026-12-15：漂移复核——"精确事实型问题不是主场"一条确认；补与 [[og-rag]] 的对照（OG-RAG 以 GraphRAG 默认抽取为基线）。
- 2026-12-09：/extract-knowledge 收入 RAG 系列 02、03、05：新增 7 条（三类问题、索引六步与 75%、四种查询模式、开源库现状、综述式回答、全局型问题怎么评、有据与类型漂移）。PIKE-RAG 另建 [[pike-rag]]（RAG 04 专文触发 HOLD 阈值），alias 移走；本页出自 GraphRAG 系列 01 的 PIKE-RAG 一条保留。GraphRAG README、Indexing Methods、CLI、Accelerator 归档页、LazyGraphRAG 博客逐项核对一致。
- 2026-12-06：/extract-knowledge 建页（GraphRAG 系列 01、02）。structural-gaps 第 1 节 `graphrag` 名词缺口（3 篇）。LazyGraphRAG（3 篇提到）、PIKE-RAG（2 篇）作本页 Claim 与 alias，不单独建页。PIKE-RAG、LazyGraphRAG、GraphRAG Outputs 三处数字与原文逐项核对一致。

## 关联概念

- [[rag-architecture-comparison]] — `part-of` RAG 架构里"在图上检索"的那一支，与向量 RAG、AgenticRAG 并列
- [[graph-engineering]] — `implements` graph engineering 含义③（知识图）最常见的工程形态
- [[enterprise-ontology]] — `contrasts` 有内容没栏目 vs 有栏目没内容；接起来的方向是让抽取按本体的栏目填
- [[personal-knowledge-compiler]] — `contrasts` 模型抽取、关系无类型的图 vs 自己写出来、九类关系各带描述的 wiki 图
- [[pike-rag]] — `contrasts` 都重做知识加工：GraphRAG 写整体结构、答案综述式；PIKE 写"知识怎么被找到"、答案短而确定
- [[og-rag]] — `contrasts` LLM 通用抽取、关系无类型 vs 本体事先定字段、整组召回事实；OG-RAG 拿本页默认抽取做基线
- [[agentic-rag]] — `contrasts` 改知识 vs 改查询；作者推荐把 GraphRAG 作为 Agentic RAG 之下处理全局型问题的工具

## 关联方法

- [[ontology-coverage-testing]] — `uses` 四组对比按关系路径统计覆盖，免得平均分好看只是因为题目没走到难的分支
- [[rag-staged-rollout]] — `part-of` 演进路线第 4 步（结构侧）：小语料试建、只对全局型问题调用

## 来源日记

- [[GraphRAG系列01：GraphRAG的图和本体的图]] — 输出表无关系类型、栏目与便条、TBox / ABox、PIKE-RAG 全文要点与数字、接起来的六个难点
- [[GraphRAG系列02：LazyGraphRAG与本体先行]] — LazyGraphRAG 机制与成本、评测指标的适用范围、"不是都该 lazy"三条、本体先行做法与按问题分工
- [[2026-12-03-周四]] — GraphRAG 系列 01、02 成文
- [[RAG系列03：GraphRAG的适用边界]] — 三类问题、索引六步、四种查询、开源库现状、实测边界、全局型问题怎么评、三步落地
- [[RAG系列02：三种方案各改了哪一环]] — 四环节里与 PIKE-RAG 的对照、综述式回答
- [[RAG系列05：LLM抽取的知识怎么保证正确]] — 有据、忠实过关，合规、完整、真实无从对照
- [[2026-12-08-周二]] — RAG 系列 01~05 成文（追踪任务"对比 graphrag 和 ontology"下的 ✅ 行）
