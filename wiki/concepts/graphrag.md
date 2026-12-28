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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[graphrag-c01]] GraphRAG 的输出里实体有类型、关系没有类型——relationships 表只有 source、target、description 和 weight，一条边的含义全在那句描述里（可用 · active）
- [[graphrag-c02]] 本体与 GraphRAG 的图是"有栏目没内容"与"有内容没栏目"——知识图谱领域本有类型层与事实层之分（TBox / ABox），GraphRAG 为省掉专家建模有意把 schema 做弱（待验证 · active）
- [[graphrag-c03]] PIKE-RAG 的核心不是实体关系图，而是多层异构图、用原子问题做索引和按知识拆解任务；问题按难度分 L1~L4，同一个问题属于哪一类会随知识库里有什么而变（可用 · active）
- [[graphrag-c04]] LazyGraphRAG 把理解全部推迟到查询时——索引只用 NLP 抽名词短语、按共现连边并划分社区，不调用 LLM；索引成本与向量 RAG 相同，是完整 GraphRAG 的 0.1%（可用 · active）
- [[graphrag-c05]] LazyGraphRAG 的"全面胜出"量的是全面性、多样性、对读者的帮助，由 LLM 两两打分，不衡量事实准确率——不能直接搬到要求答案准确的专业场景（可用 · active）
- [[graphrag-c06]] 作者自己说"不是所有图增强 RAG 都该 lazy"，三条理由是判断而非实验结论；第三条"为查询预先抽取论断和主题"的前提是先知道哪些值得抽，专家本体恰好给出这个答案（可用 · active）
- [[graphrag-c07]] 把本体与 GraphRAG 接起来难在六处——类型漂移、实体对不齐、粒度不一致、没有标准答案、本体一改就要重抽、不是所有问题都需要图（待验证 · active）
- [[graphrag-c08]] 本体先行与 LazyGraphRAG 按问题类型分工——核心业务文档按本体约束抽取、与结构化数据共用 ID，其余走 Lazy 或向量检索，Agent 先读本体再决定走哪条路；"核心"按三条判断划定，不按比例（待验证 · active）
- [[graphrag-c09]] 问题分三类，只有两类需要图——全局型（整体在讲什么、反复出现的模式，对应 Global）、关联型（某个实体和哪些有关，对应 Local / DRIFT）；精确事实型交给向量 RAG、Agentic RAG 或 PIKE-RAG（待验证 · active）
- [[graphrag-c10]] 索引六步——切文本单元、LLM 抽实体关系（可选 claims）、同实体描述归并、Leiden 多层社区检测、LLM 写社区报告、向量化；产物是一组可直接打开检查的 Parquet 表，图抽取约占索引成本的 75%（可用 · active）
- [[graphrag-c11]] 四种查询模式——Global 对所选层级全部社区报告做 map-reduce、每份报告一次模型调用，层级越细越具体也越贵，适合少量高价值问题而非高并发；Local 从实体取邻域；DRIFT 先用社区报告扩大起点再逐步追问；Basic 是普通 Top-K，官方放进来作对照（可用 · active）
- [[graphrag-c12]] 开源库现状——microsoft/graphrag 已"largely in maintenance mode"、不再加新功能；Fast 索引用 NLP 名词短语与同块共现替代 LLM 抽取，默认 NLTK 主要适合英文；LazyGraphRAG 不在开源库、经 Microsoft Discovery 提供；Azure 上的 Solution Accelerator 2025-05-27 归档（可用 · active）
- [[graphrag-c13]] 精确事实型问题不是 GraphRAG 的主场——它"答到了"但回答是一段综述，倾向复述问题、夹带图元信息，改 QA prompt 也压不住；要确定答案时是缺点，要"帮我理解这批资料"时是优点（待验证 · active）
- [[graphrag-c14]] 全局型问题没有唯一答案，按全面性、多样性、赋能性（加直接性作对照）由 LLM 两两比较，企业里再加人工抽样；答案不好先看中间产物，修法是 prompt tuning、调分块、调社区层级，而不是换模型（可用 · active）
- [[graphrag-c15]] 每条关系带来源文本单元 ID、回答引用能一路点回原文——这保证了"有据"，却挡不住开放抽取的粒度与类型漂移：鲁迅散文实测 1,368 节点、1,432 条关系，"鲁迅的父亲""鲁迅的书桌"被抽成独立实体，书桌类型是 GEO（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[enterprise-ontology-c16]] 关系要分两层维护——定义层由领域专家像代码一样评审、版本化，变化慢；实例层大多自动产生，来源有四种：从结构化数据映射、从文档抽取、由规则推出、专家手工补（待验证 · active）
- [[enterprise-ontology-c21]] LLM 抽取的知识"对不对"可拆成五层——有据、忠实、合规、完整、真实；开放抽取天然能做到有据、可抽样测忠实，合规与完整没有本体就无从判断，真实只有数据和业务的负责人能回答——本体先要做的是让"错"有定义（待验证 · active）
- [[og-rag-c05]] 实验里上下文召回明显高于 RAG、RAPTOR、GraphRAG，但题目、标准答案和评分都由 LLM 生成，农业数据是专有的，GraphRAG 用默认抽取提示词，而且没有消融——测到的是"本体指导抽取 + 超边检索"整条管线的效果，超边本身贡献多少不知道（可用 · active）
- [[og-rag-c07]] OG-RAG、GraphRAG、PIKE-RAG 都出自微软，但来自不同团队，不是一条演进线——GraphRAG（微软研究院，2024-04）先打底，OG-RAG（微软研究院西雅图，2024-12）与 PIKE-RAG（微软亚洲研究院，2025-01）都拿 GraphRAG 做基线，彼此没有引用、代码也不互相依赖，是对 GraphRAG 专业领域短板的两种独立回应：一个让人用本体定结构，一个让 LLM 从语料里归纳结构（可用 · active）
- [[personal-knowledge-compiler-c07]] 一个维护良好的 wikilink vault 已经是 80% 的 GraphRAG 索引——实体消解从构造上解决、索引成本为零（待验证 · outdated）
- [[pike-rag-c06]] PIKE-RAG 越偏精确检索优势越大、越偏开放生成差距越小——中文 LawBench 法条背诵 GPT-4 判准确率 GraphRAG Local 16.6 对 PIKE 90.1，法律咨询 58.8 对 61.7（可用 · active）
- [[pike-rag-c08]] microsoft/PIKE-RAG 仓库已归档、只读，最后一次推送在 2025-09-10——引用它的代码作参考实现可以，不要指望上游继续演进（可用 · active）
- [[rag-architecture-comparison-c10]] 基础 RAG 隐含三个前提，各被一类问题打破——答案在一两段里（全局归纳问题 → GraphRAG）、问题和正文长得像（术语与字面精确 → Hybrid 与术语标签）、Top-K 拼起来就能答（噪声、条款切断、多条件 → 重排、结构切分、问题分解）（待验证 · active）
- [[rag-architecture-comparison-c12]] 按知识加工、索引、查询、生成四个环节定位，Agentic RAG 只改查询，GraphRAG 与 PIKE-RAG 都重做知识加工但写进去的不同——写进去什么决定能回答什么，所以三者叠加：离线把知识侧产物写成检索字段，在线按问题类型路由（待验证 · active）
- [[rag-architecture-comparison-c13]] OG-RAG 是改知识加工的第四种做法——结构由人用本体事先定好、实例交给 LLM 按结构填，检索时整组召回；它和 GraphRAG、PIKE-RAG 出自微软不同团队，前后差几个月，后两者都拿 GraphRAG 做基线却互不引用，是对 GraphRAG 专业领域短板的两种独立回应（可用 · active）
- [[rag-staged-rollout-c01]] 路由比替换划算——一个客户案例里，全部问题混评时 GraphRAG 不优于基线 RAG，只把它擅长的全局型、关联型问题和基线得分偏低的问题交给它，两类都有提升（已验证 · active）

**说明本页关联的 Claim**

- [[agentic-rag]] `contrasts` 本页：[[graphrag-c09]]
- [[enterprise-ontology]] `contrasts` 本页：[[enterprise-ontology-c21]]、[[graphrag-c02]]
- 本页 `contrasts` [[agentic-rag]]：[[graphrag-c09]]
- 本页 `contrasts` [[enterprise-ontology]]：[[graphrag-c02]]
- 本页 `contrasts` [[og-rag]]：[[og-rag-c05]]、[[og-rag-c07]]
- 本页 `contrasts` [[personal-knowledge-compiler]]：[[personal-knowledge-compiler-c07]]
- 本页 `contrasts` [[pike-rag]]：[[graphrag-c03]]、[[pike-rag-c06]]
- 本页 `is-a` [[rag-architecture-comparison]]：[[rag-architecture-comparison-c10]]、[[rag-architecture-comparison-c12]]
- 本页 `part-of` [[rag-staged-rollout]]：[[rag-staged-rollout-c01]]
- [[og-rag]] `contrasts` 本页：[[og-rag-c05]]、[[og-rag-c07]]
- [[personal-knowledge-compiler]] `contrasts` 本页：[[personal-knowledge-compiler-c07]]
- [[pike-rag]] `contrasts` 本页：[[graphrag-c03]]、[[pike-rag-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-15：漂移复核——"精确事实型问题不是主场"一条确认；补与 [[og-rag]] 的对照（OG-RAG 以 GraphRAG 默认抽取为基线）。
- 2026-12-09：/extract-knowledge 收入 RAG 系列 02、03、05：新增 7 条（三类问题、索引六步与 75%、四种查询模式、开源库现状、综述式回答、全局型问题怎么评、有据与类型漂移）。PIKE-RAG 另建 [[pike-rag]]（RAG 04 专文触发 HOLD 阈值），alias 移走；本页出自 GraphRAG 系列 01 的 PIKE-RAG 一条保留。GraphRAG README、Indexing Methods、CLI、Accelerator 归档页、LazyGraphRAG 博客逐项核对一致。
- 2026-12-06：/extract-knowledge 建页（GraphRAG 系列 01、02）。structural-gaps 第 1 节 `graphrag` 名词缺口（3 篇）。LazyGraphRAG（3 篇提到）、PIKE-RAG（2 篇）作本页 Claim 与 alias，不单独建页。PIKE-RAG、LazyGraphRAG、GraphRAG Outputs 三处数字与原文逐项核对一致。

## 关联概念

- [[rag-architecture-comparison]] — `is-a` 一种在图上检索的 RAG，与向量 RAG、AgenticRAG 并列
- [[graph-engineering]] — `implements` graph engineering 含义③（知识图）最常见的工程形态
- [[enterprise-ontology]] — `contrasts` 有内容没栏目 vs 有栏目没内容；接起来的方向是让抽取按本体的栏目填
- [[personal-knowledge-compiler]] — `contrasts` 模型抽取、关系无类型的图 vs 自己写出来、九类关系各带描述的 wiki 图
- [[pike-rag]] — `contrasts` 都重做知识加工：GraphRAG 写整体结构、答案综述式；PIKE 写"知识怎么被找到"、答案短而确定
- [[og-rag]] — `contrasts` LLM 通用抽取、关系无类型 vs 本体事先定字段、整组召回事实；OG-RAG 拿本页默认抽取做基线
- [[agentic-rag]] — `contrasts` 改知识 vs 改查询；作者推荐把 GraphRAG 作为 Agentic RAG 之下处理全局型问题的工具

## 关联方法

- [[rag-staged-rollout]] — `part-of` 演进路线第 4 步（结构侧）：小语料试建、只对全局型问题调用

## 来源日记

- [[GraphRAG系列01：GraphRAG的图和本体的图]] — 输出表无关系类型、栏目与便条、TBox / ABox、PIKE-RAG 全文要点与数字、接起来的六个难点
- [[GraphRAG系列02：LazyGraphRAG与本体先行]] — LazyGraphRAG 机制与成本、评测指标的适用范围、"不是都该 lazy"三条、本体先行做法与按问题分工
- [[2026-12-03-周四]] — GraphRAG 系列 01、02 成文
- [[RAG系列03：GraphRAG的适用边界]] — 三类问题、索引六步、四种查询、开源库现状、实测边界、全局型问题怎么评、三步落地
- [[RAG系列02：三种方案各改了哪一环]] — 四环节里与 PIKE-RAG 的对照、综述式回答
- [[RAG系列05：LLM抽取的知识怎么保证正确]] — 有据、忠实过关，合规、完整、真实无从对照
- [[2026-12-08-周二]] — RAG 系列 01~05 成文（追踪任务"对比 graphrag 和 ontology"下的 ✅ 行）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 graphrag `is-a` rag-architecture-comparison；去掉关系 graphrag `part-of` rag-architecture-comparison｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 73cd53ed
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜去掉关系 graphrag `uses` ontology-coverage-testing｜—｜退役关系 [[graphrag]] `uses` [[ontology-coverage-testing]]：GraphRAG 不使用本体覆盖测试；enterprise-ontology-c21 讲的是本体与开放抽取的差别，已挂在 contrasts 边上（2026-12-25 第三轮）｜校验 774df4e9
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[graphrag]] `implements` [[graph-engineering]]｜—｜批准关系 [[graphrag]] `implements` [[graph-engineering]]：GraphRAG 是图工程的一种实现（2026-12-25 第三轮）｜校验 774df4e9
