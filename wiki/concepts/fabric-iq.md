---
title: "Fabric IQ"
created: "2026-12-06"
updated: "2026-12-16"
tags:
  - wiki
  - concept
  - fabric-iq
  - microsoft-fabric
  - ontology
aliases:
  - "Fabric IQ 本体"
  - "Fabric IQ"
  - "Microsoft Fabric IQ"
  - "Fabric IQ Ontology"
related:
  - "[[enterprise-ontology]]"
  - "[[ontology-coverage-testing]]"
  - "[[graphrag]]"
  - "[[rag-architecture-comparison]]"
  - "[[microsoft-iq]]"
  - "[[apache-ossie]]"
  - "[[semantic-layer]]"
  - "[[owl]]"
---

# Fabric IQ（Fabric IQ 本体）

## 摘要

Fabric IQ 是 Microsoft Fabric 里的本体（ontology）产品，是 [[enterprise-ontology]] 在数据平台上的一个实例：它把实体类型、关系、规则和指标集中定义一次，绑定到 lakehouse、eventhouse 和语义模型里的数据上，数据留在原系统，本体自己不是查询引擎。当前是新版体验（preview，新建的本体默认就是新版）。

新版的分工是：本体存定义与绑定，ontology agent 按实体绑在哪里选 SQL、KQL、DAX 或 GQL 生成查询并把查询亮出来；图执行是可选的、按需物化；改本体先出提案再写入。它不执行自然语言规则、不校验数据约束、暂不支持按父类做多态查询，也不提供覆盖测试，这些要在 PoC 里单独设计（见 [[ontology-coverage-testing]]）。建模上的硬边界是键只能单值、一张表只能有一种绑定用途、图要先物化；从 Power BI 语义模型一键生成本体时，键和角色要人复核，语义视图（预览）接的是 [[apache-ossie]] 旧草案的子集。2026-03 两篇旧版文章的 Claim 留在 [[enterprise-ontology]]，已按新版修订或加限定。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[fabric-iq-c01]] Fabric IQ 是数据不动的虚拟层，查询由 Agent 生成——ontology agent 按绑定选引擎（eventhouse 用 KQL、lakehouse 用 SQL、语义模型用 DAX、有物化图时关系遍历用 GQL），展示实际执行的查询，但它是模型在生成查询，不是确定性的编译器（可用 · active）
- [[fabric-iq-c02]] 新版业务规则只存不执行——规则用自然语言写，ontology 不拿它跑数据也不执行动作，MCP 的 list_ontology_rules 只读；旧版的 Activator 集成新版没有，硬规则要在本体之外写成确定性检查（可用 · active）
- [[fabric-iq-c03]] 继承能建模但不能多态查询——查父类型不会自动返回派生类型的实例，经 MCP 查询也一样；层级多的本体要专门设计"按父类提问"的测试题（可用 · active）
- [[fabric-iq-c04]] 图执行是可选层、按需物化——每个本体都能生成一个只有 schema 的图结构，物化是按映射把 delta 表的行写成节点和边；要求实体设主键、只收 lakehouse 或镜像库的 delta 表，绑定语义模型、无绑定或多底表的实体进不了图，源数据变了要手动或定时刷新（可用 · active）
- [[fabric-iq-c05]] 改本体先出提案再写入——默认 Plan 模式只发现、起草、校验、查询和预览，切到 Act 才写；补丁保留稳定 ID，命名版本可整体恢复，但不能单独撤销 agent 的某一步（可用 · active）
- [[fabric-iq-c06]] Fabric IQ 解决的是统一语义与过程透明，不是正确性保证——规则执行、数据约束校验、多态查询、覆盖测试四块要在 PoC 里自己补，不能默认平台已兜住（可用 · active）
- [[fabric-iq-c07]] 新版本体的键只能是单值、一张表只能有一种绑定用途——`keyProperty` 只能写一个属性（规范写明 scalar and singular），复合身份要在上游生成稳定键；同一张表不能既是某个实体的 backing table、又是关系的 junction table，否则报 `BackingTableBoundMoreThanOnce`；要在关系上保留属性（如分摊金额），就把中间表做成实体，用两条有向关系连两端（可用 · active）
- [[fabric-iq-c08]] 从语义模型一键生成本体的边界——表变实体类型、列变属性、已定义的关系变关系类型、DAX 度量变本体指标（公式仍由源模型维护）；生成后要手动复核实体键（尤其多键场景）、给关系类型绑定数据、重命名、整体复查，时序属性不自动建；"下单客户还是付款客户"这类角色歧义生成器不知道，要人确认；语义视图（预览）的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[apache-ossie-c01]] Ossie 是交换格式而非逻辑语言——前身 OSI 的核心是在 BI、AI 工具之间交换语义模型，因为光统一模型结构仍不知道两个字段是不是同一业务身份，工作组才加了本体与映射两份文档；支持本体和映射的 PR 于 2026-05-29 合入，项目 2026-06-22 进入 Apache 孵化，是两条不同的时间线（可用 · active）
- [[enterprise-ontology-c02]] Fabric IQ 把 Ontology 作为核心 item，目前仍是预览（可用 · active）
- [[enterprise-ontology-c07]] Fabric IQ Graph 是 LPG 图数据库引擎——Ontology 定义语义、ontology agent 负责路由、Graph 执行关系计算（可用 · active）
- [[enterprise-ontology-c10]] Palantir 与 Fabric IQ 都用本体，但定位不同——前者是企业操作系统的核心抽象、读写统一，后者是数据平台的语义统一层、偏重读端（可用 · active）
- [[enterprise-ontology-c14]] 存储这一层，本体的关系和第三范式没有本质区别——Palantir 的 link type 一对一、一对多用外键支撑，多对多用 join table 数据集；Fabric IQ 建关系时可指定一张 mapping table，不指定就用两边实体表的列直接连（可用 · active）
- [[enterprise-ontology-c16]] 关系要分两层维护——定义层由领域专家像代码一样评审、版本化，变化慢；实例层大多自动产生，来源有四种：从结构化数据映射、从文档抽取、由规则推出、专家手工补（待验证 · active）
- [[enterprise-ontology-c20]] 语义模型回答"怎么算"，本体回答"是什么"——度量值是查询时按筛选条件现算的统计口径，不是实体属性；Fabric IQ 能从语义模型生成本体，但不重新实现 DAX，度量值挂到实体上成为指标（可用 · active）
- [[enterprise-ontology-c23]] 专家定栏目、LLM 往栏目里填——专家时间只花在三处：定 5~10 个实体类型与关系（从主数据表或 LLM 草稿删改）、裁决栏目外的候选池、给出黄金集与分层抽样判卷标准；与 PIKE-RAG 的关系是"本体做骨架、PIKE 供血"（待验证 · active）
- [[enterprise-ontology-c26]] 同一组数据分四问、落在四层上——"报表算几笔"是语义模型（粒度与口径）、"这笔付款对应哪张订单"是本体与映射（身份、角色、关系；哪列识别哪个对象）、"分摊了多少"是 OWL 的三元关系与身份推理、"从订单走到发票"是实例图（明确的边、先物化）；口径不统一先做语义模型，多来源多标识、角色歧义或多应用复用时本体与映射才有价值，多跳路径再看图，规则要执行先问由谁执行（待验证 · active）
- [[enterprise-ontology-c28]] 同叫"约束"，四处执行者各不相同——OWL 公理参与开放世界推理（`hasKey` 合并同键对象、单值属性两个不同值才不一致，缺一条链接不报错）；SHACL 是封闭世界校验（`sh:minCount 1` 列出缺填记录）；Ossie 的 `requires` / `derived_by` 是交换时带着的表达式，由接收方决定怎么执行；Fabric IQ 的业务规则是给 Agent 读的自然语言，平台不执行；数据库 `UNIQUE` 则是写入时拒绝——三家写法不同，是因为 OWL 2 是逻辑语言、Ossie 是交换格式、Fabric IQ 是产品（可用 · active）
- [[microsoft-iq-c01]] Microsoft IQ 是给 agent 供上下文的一层，分四块——Work IQ 管人怎么工作、Fabric IQ 管业务实体与数据、Foundry IQ 管制度与权威文档、Web IQ 管外部信息（可用 · active）
- [[ontology-coverage-testing-c03]] 平台自带的"自测"只能算冒烟测试——Fabric IQ 发布后 agent 自己出题、自己用查询回答，题目是模型出的、没有标准答案，覆盖测试的六项里大半要自己补（可用 · active）
- [[owl-c08]] 开放世界下公理的存在性不等于数据的完整性——本体声明"每笔支付都关联某个订单"（`someValuesFrom`），数据里缺了这条链接，推理机并不报错，因为这个值可以存在、只是还没写出来；要列出缺填的记录，在 RDF 上用 SHACL 的 `sh:minCount 1`，在源数据上写一条 SQL 校验（已验证 · active）
- [[owl-c09]] OWL 的属性只有二元——"付款、发票、金额"这样的三元关系按 W3C 多元关系模式引入一个中间类（`PaymentAllocation`），用三条属性表达三个角色，再用 `hasKey` 声明复合身份；OWL 2 适合做 O 层（形式语义、一致性检查、推隐含关系），它不管指标口径（仍由 SQL、DAX 或语义模型定义），也不管数据从哪来（关系表到 RDF 的映射另配，如 W3C 的 R2RML）（可用 · active）
- [[rag-architecture-comparison-c02]] Fabric IQ 与 Foundry IQ 互补（可用 · active）
- [[semantic-layer-c06]] OntologyBench 把语义层算进企业本体的三层之一（S 层：文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值），下游实验显示 S、M 层准确比 O 层丰富更重要；但"三层"的切法各家不同——Ontology 04 的 S 层不含文件解析与整形，Fabric IQ 概览的"三个能力层"是产品架构，名字相同、切法不完全一样（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[ontology-coverage-testing]]：[[fabric-iq-c06]]、[[ontology-coverage-testing-c03]]
- 本页 `contrasts` [[owl]]：[[fabric-iq-c07]]、[[owl-c09]]
- 本页 `contrasts` [[semantic-layer]]：[[fabric-iq-c08]]、[[semantic-layer-c06]]
- 本页 `implements` [[enterprise-ontology]]：[[enterprise-ontology-c02]]、[[enterprise-ontology-c07]]、[[enterprise-ontology-c10]]、[[enterprise-ontology-c14]]、[[enterprise-ontology-c20]]、[[enterprise-ontology-c28]]
- 本页 `part-of` [[microsoft-iq]]：[[microsoft-iq-c01]]、[[rag-architecture-comparison-c02]]
- 本页 `uses` [[apache-ossie]]：[[fabric-iq-c07]]
- [[ontology-coverage-testing]] `contrasts` 本页：[[fabric-iq-c06]]、[[ontology-coverage-testing-c03]]
- [[semantic-layer]] `contrasts` 本页：[[fabric-iq-c08]]、[[semantic-layer-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c06）
- 2026-12-16：/extract-knowledge 收入 Ontology 系列 04：新增 2 条（单值键与绑定用途、从语义模型生成本体的边界与语义视图）。规则只存不执行、`list_ontology_rules` 只读在 04 再次出现，与已有 Claim 一致，未重复收入。

- 2026-12-06：/extract-knowledge 建页（Ontology 系列 02、03）。Fabric IQ 原是 [[enterprise-ontology]] 的 alias；新版文档与 2026-03 旧版文章多处对不上（规则接 Activator、Graph 自动生成），且 5 篇文章围绕它展开，按 2b 作为 enterprise-ontology 的实例单独建页，alias 从 enterprise-ontology 移到本页。旧版 Claim 留在原页，已修订"Graph 自动生成"一条并给"可推理、可行动"一条加新版限定。

## 关联概念

- [[enterprise-ontology]] — `implements` 企业本体在数据平台上的实例：数据不动的虚拟语义层
- [[ontology-coverage-testing]] — `contrasts` 平台兜住了统一语义与透明，覆盖测试的六项做法里大半要自己补
- [[graphrag]] — `contrasts` 本体这一侧有栏目没内容；GraphRAG 的抽取若要受约束，栏目从这里来
- [[microsoft-iq]] — `part-of` Microsoft IQ 四块里管业务实体与数据的那一块（"Fabric IQ provides context on business entities and data"）
- [[apache-ossie]] — `uses` 语义视图（预览）的 YAML 基于 Ossie 0.2.0.dev0 子集；Microsoft 转换器把 Power BI 语义模型与 Ossie 0.3.0.dev0 双向互转
- [[semantic-layer]] — `contrasts` Power BI 语义模型管口径（DAX 度量），本体管实体与关系；从语义模型生成本体时度量变指标、公式仍归源模型
- [[owl]] — `contrasts` Fabric IQ 的键只能是单值、复合身份要上游生成；OWL 用 hasKey 由推理机认同复合身份

## 来源日记

- [[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]] — 新版边界：agent 选引擎、规则只存不执行、多态查询与物化限制、Plan / Act、哪些要自己补
- [[Ontology系列02：本体能翻译成多少SQL]] — 虚拟层 vs Palantir 对象存储、DAX 指标与语义模型
- [[Microsoft-Fabric-IQ与本体论]] — 2026-03 旧版体验（开头已加"旧版"说明）
- [[Fabric-IQ本体管理实操]] — 2026-03 旧版实操（开头已加"旧版"说明）
- [[2026-12-03-周四]] — Ontology 系列 01~03 成文
- [[Ontology系列04：语义模型、本体、映射和图]] — 单值键与 junction table 限制、分摊做实体、图先物化、从语义模型生成本体的边界、语义视图
- [[2026-12-15-周二]] — Ontology 系列 04 成文

## 修改记录

- 2026-12-23 22:26｜人工（用户裁决，Claude Code 执行）｜新增关系 fabric-iq `part-of` microsoft-iq；去掉关系 fabric-iq `part-of` rag-architecture-comparison｜—｜用户裁决：Fabric IQ 是 Microsoft IQ（agent 上下文层）的一部分，不是 RAG 的组成部分；官方 Fabric IQ 概览页原文为依据｜校验 deff809d
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[fabric-iq]] `contrasts` [[graphrag]]｜—｜批准关系 [[fabric-iq]] `contrasts` [[graphrag]]：本体产品与无 schema 图的对比（2026-12-25 第三轮）｜校验 deff809d
