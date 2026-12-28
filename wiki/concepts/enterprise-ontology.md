---
title: "Enterprise Ontology"
created: "2026-04-13"
updated: "2026-12-16"
tags:
  - wiki
  - concept
  - ontology
  - data-platform
  - fabric-iq
  - palantir
  - semantic-layer
aliases:
  - "企业本体论"
  - "Enterprise Ontology"
  - "Palantir Ontology"
related:
  - "[[ontology-philosophy]]"
  - "[[rag-architecture-comparison]]"
  - "[[fabric-iq]]"
  - "[[graphrag]]"
  - "[[ontology-coverage-testing]]"
  - "[[owl]]"
  - "[[ontology-learning]]"
  - "[[og-rag]]"
  - "[[oa-rag]]"
  - "[[pike-rag]]"
  - "[[semantic-layer]]"
  - "[[apache-ossie]]"
---

# Enterprise Ontology

## 摘要

企业数据在数据湖中实现了物理统一，但语义仍然碎片化——不同团队对"客户"、"订单"、"产品"的解释不一致。Ontology 作为统一语义定义层，让所有下游工具（Power BI、Notebook、AI Agent）共享同一套业务词汇。Microsoft Fabric IQ 是微软首次在数据平台产品中正式采用"Ontology"一词。Palantir Ontology 则是从静态数据地图升级为实时导航系统，具有 Action Types 的行动闭环能力。

落到存储上，本体的关系就是外键和关联表，和第三范式没有本质区别；差别在意思写在哪——本体按业务含义组织、意思更严，松开的是和物理存储的绑定，是一层与存储解耦的语义层。本体自己通常不是查询引擎：实体、属性、固定步数的关系能确定性地翻译成 SQL，传递和多跳要靠递归或图，约束只能校验，自然语言规则交给模型（OWL 2 QL 为"一定能改写成 SQL"主动砍掉了传递、函数性、关系链和同一实体声明）。Fabric IQ 的新版细节见 [[fabric-iq]]，覆盖程度怎么测见 [[ontology-coverage-testing]]，与 GraphRAG 的关系见 [[graphrag]]。拿同一组订单、支付、发票数据分四问，语义模型管粒度与口径、本体与映射管身份角色与哪列识别哪个对象、OWL 管推理、实例图管路径——"怎么算"那一层见 [[semantic-layer]]，跨工具交换这三份定义的格式见 [[apache-ossie]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[enterprise-ontology-c01]] 企业数据物理统一但语义碎片化（待验证 · active）
- [[enterprise-ontology-c02]] Fabric IQ 把 Ontology 作为核心 item，目前仍是预览（可用 · active）
- [[enterprise-ontology-c03]] Fabric IQ 的 Ontology 让数据可理解，但推理和行动需另靠其他组件（可用 · active）
- [[enterprise-ontology-c04]] Palantir Ontology 是语义与动作的操作层而非单纯数据库（可用 · active）
- [[enterprise-ontology-c05]] DDD 是"蓝图思维"，Palantir Ontology 超越纯数据建模（可用 · active）
- [[enterprise-ontology-c06]] Ontology 为 AI/ML 模型提供结构化语义基础（待验证 · active）
- [[enterprise-ontology-c07]] Fabric IQ Graph 是 LPG 图数据库引擎——Ontology 定义语义、ontology agent 负责路由、Graph 执行关系计算（可用 · active）
- [[enterprise-ontology-c08]] Palantir Ontology 的四类构件分语义层与动力层——Object Type、Link Type、Interface 描述"有什么、怎么关联、有什么共性"，Action Type 与 Function 描述"能做什么、怎么变"；能读也能写，是它与 BI 语义层的根本区别（可用 · active）
- [[enterprise-ontology-c09]] 本体在 AI 平台里承担三件事——把 LLM 的回答锚定在定义好的实体与关系上、把已有业务流程变成 AI 可调用的工具、把 AI 决策带着人工审核与审计写回业务系统（可用 · active）
- [[enterprise-ontology-c10]] Palantir 与 Fabric IQ 都用本体，但定位不同——前者是企业操作系统的核心抽象、读写统一，后者是数据平台的语义统一层、偏重读端（可用 · active）
- [[enterprise-ontology-c11]] 本体、DDD、Data Mesh 回答的是三个不同问题——DDD 教你怎么正确描述一个领域，Data Mesh 决定谁拥有数据、谁对质量负责，本体管数据如何被理解和操作；三者互补而不是替代（待验证 · active）
- [[enterprise-ontology-c12]] 从数据到业务的落地是三步——把表重塑成对象与链接、让全组织对同一个对象说同一种语言、定义可执行的操作形成"决策再录入"的闭环；统一语言靠数据、逻辑、操作三层的活模型，而不是一份数据字典（待验证 · active）
- [[enterprise-ontology-c13]] 本体不是买来就能用的产品，而是要深度实施的方案——派驻前线部署工程师手工梳理每个对象类型和关系，AI 能辅助但业务理解靠人；全组织共享后还要解决变更冲突、版本发布与权限隔离（可用 · active）
- [[enterprise-ontology-c14]] 存储这一层，本体的关系和第三范式没有本质区别——Palantir 的 link type 一对一、一对多用外键支撑，多对多用 join table 数据集；Fabric IQ 建关系时可指定一张 mapping table，不指定就用两边实体表的列直接连（可用 · active）
- [[enterprise-ontology-c15]] 本体和第三范式的差别在"意思写在哪里"——本体在意思上更严（类有定义和层级，关系有名字、定义、方向和约束），真正松开的是和物理存储的绑定；本体是一层按业务含义组织、与存储解耦、映射回底层数据、让下游共用一套理解的语义层（待验证 · active）
- [[enterprise-ontology-c16]] 关系要分两层维护——定义层由领域专家像代码一样评审、版本化，变化慢；实例层大多自动产生，来源有四种：从结构化数据映射、从文档抽取、由规则推出、专家手工补（待验证 · active）
- [[enterprise-ontology-c17]] 统一 ID 是本体的前提，不是本体的产物——把 ERP 的客户和 CRM 的客户认成同一个是主数据管理和实体解析的工作，没有本体也能做；本体需要它并给它一个明确位置（待验证 · active）
- [[enterprise-ontology-c18]] 加一种关系的物理成本两边差不多，真正的差别是改完以后下游能不能共用同一套定义；数据早就在、只差一次声明时，本体确实更省事（待验证 · active）
- [[enterprise-ontology-c19]] 本体里的东西按执行方式分五条路——实体、属性和固定步数的关系翻译成源系统查询（OBDA，如 Ontop 把 SPARQL 改写成 SQL）；传递与不定步数路径走递归 SQL 或图引擎；约束只能写成校验查询（如 SHACL）、不能据此推理；同一实体交给主数据管理事先做掉；自然语言规则交给模型（待验证 · active）
- [[enterprise-ontology-c20]] 语义模型回答"怎么算"，本体回答"是什么"——度量值是查询时按筛选条件现算的统计口径，不是实体属性；Fabric IQ 能从语义模型生成本体，但不重新实现 DAX，度量值挂到实体上成为指标（可用 · active）
- [[enterprise-ontology-c21]] LLM 抽取的知识"对不对"可拆成五层——有据、忠实、合规、完整、真实；开放抽取天然能做到有据、可抽样测忠实，合规与完整没有本体就无从判断，真实只有数据和业务的负责人能回答——本体先要做的是让"错"有定义（待验证 · active）
- [[enterprise-ontology-c22]] 结构化主数据是最便宜的"标准答案"——ERP、PIM、物料主数据里的含量、代码、别名、上市日期，可以直接和文档抽取的同一事实对账；对账的前提是实体先挂上标准 ID（待验证 · active）
- [[enterprise-ontology-c23]] 专家定栏目、LLM 往栏目里填——专家时间只花在三处：定 5~10 个实体类型与关系（从主数据表或 LLM 草稿删改）、裁决栏目外的候选池、给出黄金集与分层抽样判卷标准；与 PIKE-RAG 的关系是"本体做骨架、PIKE 供血"（待验证 · active）
- [[enterprise-ontology-c24]] 知识对了，答案也不一定对——黄金集始终检查端到端结果；精确型问题尽量让答案来自确定性路径（本体上固定步数的查询、带出处的原子问题命中），整体性问题的综述无法逐句验证，就把来源和覆盖范围告诉用户（待验证 · active）
- [[enterprise-ontology-c25]] OntologyBench 按 Palantir Foundry 与 Apache Ossie 把企业本体定义成三层——O 本体层（实体、关系、继承、约束，与存储无关）、S 语义层（文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值）、M 映射层（哪列识别哪个实体、承担哪个角色）；最容易混的是"关系"与"连接"，定义放在哪和谁来执行也是两件事（可用 · active）
- [[enterprise-ontology-c26]] 同一组数据分四问、落在四层上——"报表算几笔"是语义模型（粒度与口径）、"这笔付款对应哪张订单"是本体与映射（身份、角色、关系；哪列识别哪个对象）、"分摊了多少"是 OWL 的三元关系与身份推理、"从订单走到发票"是实例图（明确的边、先物化）；口径不统一先做语义模型，多来源多标识、角色歧义或多应用复用时本体与映射才有价值，多跳路径再看图，规则要执行先问由谁执行（待验证 · active）
- [[enterprise-ontology-c27]] 映射是本体和数据之间独立的一层，而且要分两步——语义模型的 `source` / `expression` 做"物理列 → 分析字段"，映射才做"分析模型里的记录或字段 → 本体里的对象、身份和角色"；开放标准是 R2RML / RML（Ossie 另有映射文档），开源实现如 Ontop 把 SPARQL 改写成 SQL、RMLMapper，Fabric IQ 里对应数据绑定（backing table、列映射、junction table）；几个来源各有内部键时还要一步对照或实体解析（待验证 · active）
- [[enterprise-ontology-c28]] 同叫"约束"，四处执行者各不相同——OWL 公理参与开放世界推理（`hasKey` 合并同键对象、单值属性两个不同值才不一致，缺一条链接不报错）；SHACL 是封闭世界校验（`sh:minCount 1` 列出缺填记录）；Ossie 的 `requires` / `derived_by` 是交换时带着的表达式，由接收方决定怎么执行；Fabric IQ 的业务规则是给 Agent 读的自然语言，平台不执行；数据库 `UNIQUE` 则是写入时拒绝——三家写法不同，是因为 OWL 2 是逻辑语言、Ossie 是交换格式、Fabric IQ 是产品（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[apache-ossie-c02]] 三份文档各管一层，映射也要分两层——语义模型的 `source` / `expression` 已经在做"物理列 → 分析字段"，映射文档做的是下一步"分析模型里的记录或字段 → 本体里的对象、身份和角色"（`concept_mappings` / `object_mappings` / `link_mappings`）；几个来源各有内部键时还需要一个对照或实体解析步骤（已验证 · active）
- [[fabric-iq-c08]] 从语义模型一键生成本体的边界——表变实体类型、列变属性、已定义的关系变关系类型、DAX 度量变本体指标（公式仍由源模型维护）；生成后要手动复核实体键（尤其多键场景）、给关系类型绑定数据、重命名、整体复查，时序属性不自动建；"下单客户还是付款客户"这类角色歧义生成器不知道，要人确认；语义视图（预览）的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体（可用 · active）
- [[graphrag-c02]] 本体与 GraphRAG 的图是"有栏目没内容"与"有内容没栏目"——知识图谱领域本有类型层与事实层之分（TBox / ABox），GraphRAG 为省掉专家建模有意把 schema 做弱（待验证 · active）

**说明本页关联的 Claim**

- [[apache-ossie]] `part-of` 本页：[[apache-ossie-c02]]、[[enterprise-ontology-c28]]
- 本页 `contrasts` [[graphrag]]：[[enterprise-ontology-c21]]、[[graphrag-c02]]
- 本页 `contrasts` [[pike-rag]]：[[enterprise-ontology-c23]]
- 本页 `grounds` [[rag-architecture-comparison]]：[[enterprise-ontology-c23]]
- 本页 `implements` [[ontology-philosophy]]：[[enterprise-ontology-c08]]
- 本页 `uses` [[owl]]：[[enterprise-ontology-c26]]、[[enterprise-ontology-c28]]
- [[fabric-iq]] `implements` 本页：[[enterprise-ontology-c02]]、[[enterprise-ontology-c07]]、[[enterprise-ontology-c10]]、[[enterprise-ontology-c14]]、[[enterprise-ontology-c20]]、[[enterprise-ontology-c28]]
- [[graphrag]] `contrasts` 本页：[[graphrag-c02]]
- [[pike-rag]] `contrasts` 本页：[[enterprise-ontology-c23]]
- [[semantic-layer]] `part-of` 本页：[[enterprise-ontology-c15]]、[[enterprise-ontology-c20]]、[[enterprise-ontology-c25]]、[[enterprise-ontology-c26]]、[[enterprise-ontology-c27]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——冲突检测裁决：c03、c10 统一 Activator 口径（与新版本体无集成，在底表上或经 operations agent 另用）
- 2026-12-28：/revalidate——复核 7 条：确认 5（c08 四类构件、c09 AIP 三件事、c14 存储层与第三范式、c20 DAX 归语义模型、c28 四处约束的执行者）、修订 2（c10 Fabric 本体与 Operations agent 仍在预览、规则不执行；c13 冲突处理改为分支提案与合并检查、补 AI FDE）
- 2026-12-16：/extract-knowledge 收入 Ontology 系列 04：新增 3 条（四层分工与何时需要哪层、映射分两步、同叫约束执行者不同）。新建子页 [[semantic-layer]]（解除 12-06 HOLD：structural-gaps 第 1 节 `semantic-layer` 标签 3 篇无页；关系记为 `part-of` 并写明狭义上并列、不恢复「语义层」别名）与 [[apache-ossie]]（12-15 harvest 倾向 HOLD，本次判为 OWL 同级的开放标准建页）；Ossie 版本碎片与转换器版图两条线索落到后者。
- 2026-12-15：/extract-knowledge 收入 LLMs4OL 与 OntologyBench 笔记：新增 1 条（三层企业本体）。OWL 三条（开放世界语义、译名、OWL 2 QL 边界）移到新建的 [[owl]]（structural-gaps 名词缺口），内容不变；"五条执行路线"讲企业本体落到执行层，留在本页。新建子页 [[owl]]、[[ontology-learning]]，方法 [[llm-ontology-construction]]。
- 2026-12-09：/extract-knowledge 收入 RAG 系列 05：新增 4 条（正确性五层与"让错有定义"、主数据对账、专家三处投入与 PIKE 对接、答案层正确与未解问题）。"正确性五层"不单独建页（仅 1 篇，作者自述为判断），记入 HOLD。
- 2026-12-06：/extract-knowledge 收入 Ontology 系列 01、02（含 12-05 补充的 OWL 语义、传递与关系链、DAX 与语义模型段落）：新增 9 条（存储上即外键、意思写在哪与语义层定义、关系两层与实例四来源、统一 ID 是前提、加关系成本与共用定义、OWL 模型论语义、OWL 2 QL 边界、五条执行路线、语义模型 vs 本体）。Fabric IQ 新版内容拆到 [[fabric-iq]]（alias 随之移走；同日一度加 alias「语义层」，又撤掉——语义层管"怎么算"、本体管"是什么"，不等同）；旧版两条修订："可推理、可行动"加新版限定，"Graph 自动生成"改为按需物化。覆盖测试做法建方法页 [[ontology-coverage-testing]]。
- 2026-11-24：/extract-knowledge 厚度补抽第二批：Palantir 数据本体论 +3（与 DDD、Data Mesh 的分工，三步落地路径与三层活模型，深度实施与版本协调）。
- 2026-11-24：/extract-knowledge 厚度补抽 Palantir Ontology 工程实践：新增四类构件与读写统一、在 AI 平台里的三重角色、与 Fabric IQ 的定位差别三条。
- 2026-08-04：回补 Fabric IQ Graph 深潜章节——LPG 引擎、GQL、语义路由/计算层分工、表到图转换与当前限制；页面由 stale 注入新活跃证据。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、确认 2

## 关联概念

- [[ontology-philosophy]] — `implements` 本体论在企业数据语义层的落地
- [[rag-architecture-comparison]] — `grounds` Ontology 是企业级 RAG 的语义基础层
- [[graphrag]] — `contrasts` 有栏目没内容 vs 有内容没栏目；关系实例的"从文档抽取"一类
- [[pike-rag]] — `contrasts` 本体给实体节点、类型化的边和实体消解，PIKE 给往栏目里填的内容——"本体做骨架、PIKE 供血"
- [[owl]] — `uses` 计算机本体的标准表示语言；落到执行层的五条路线见本页

## 来源日记

- [[Microsoft-Fabric-IQ与本体论]] — Fabric IQ Ontology
- [[Fabric-IQ本体管理实操]] — 实操解析
- [[Palantir-Ontology的工程实践]] — Palantir 实践
- [[Palantir数据本体论：从概念到产品]] — 深度解析
- [[Ontology系列01：本体不只是外键]] — 存储上即外键、意思写在哪、关系两层、统一 ID、加关系成本
- [[Ontology系列02：本体能翻译成多少SQL]] — OWL 语义与 OWL 2 QL 边界（2026-12-15 移至 [[owl]]）、五条执行路线、语义模型与 DAX、两家产品路线
- [[2026-12-03-周四]] — Ontology 系列 01~03 成文
- [[2026-12-14-LLM能把本体建到哪一步]] — OntologyBench 三层企业本体（语义层 / 映射层 / 本体层）
- [[RAG系列05：LLM抽取的知识怎么保证正确]] — 正确性五层、让错有定义、主数据对账、专家三处投入、本体做骨架 PIKE 供血
- [[2026-12-08-周二]] — RAG 系列 01~05 成文
- [[Ontology系列04：语义模型、本体、映射和图]] — 四层分工与何时需要哪层、映射分两步、同叫约束执行者不同、三家写法为何不同
- [[2026-12-15-周二]] — Ontology 系列 04 成文

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 enterprise-ontology `part-of` fabric-iq｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 963c6dfb
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 enterprise-ontology `uses` owl｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 048e6234
