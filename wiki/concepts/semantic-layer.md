---
title: "Semantic Layer"
created: "2026-12-16"
updated: "2026-12-16"
tags:
  - wiki
  - concept
  - semantic-layer
  - semantic-model
  - data-platform
  - bi
  - ontology
aliases:
  - "语义层"
  - "语义模型"
  - "Semantic Model"
  - "指标层"
  - "Metrics Layer"
related:
  - "[[enterprise-ontology]]"
  - "[[apache-ossie]]"
  - "[[fabric-iq]]"
  - "[[ontology-learning]]"
---

# Semantic Layer（语义层 / 语义模型）

## 摘要

语义层（语义模型）回答的是"怎么算"：数据从哪来、一行代表什么、字段怎么暴露、表怎么连、度量怎么算。它管的是聚合粒度、表间连接和指标口径——同一笔订单有两笔成功扣款，报表该算几笔；订单、明细、支付三张表直接连起来求和为什么会把 ¥170 算成 ¥530。本体回答的是"是什么"（对象身份、角色、关系），两者不是一回事，也不能互相替代：所有报表要用同一个"成功付款订单数"，先把聚合粒度和统一视图或语义模型做好，本体帮不上这个忙。

在微软语境里，语义模型指 Power BI / Fabric 的一类项目（原名数据集，用 DAX 写计算）；离开微软语境，它是更宽的指标层（dbt MetricFlow、Cube、Malloy、LookML 同类）。[[apache-ossie]] 的核心规范是语义模型的开放交换格式；OntologyBench 把它作为企业本体广义三层里的 S 层（见 [[enterprise-ontology]]、[[ontology-learning]]）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[semantic-layer-c01]] 语义模型先要说清"数的是什么"——同一个问题按行数、按订单数答案不同；`COUNT(*) FILTER` 数的是符合条件的行，只有一行一单时才能直接读成订单数，按订单号去重的 `COUNT(DISTINCT)` 才是订单数（0.8 · active）
- [[semantic-layer-c02]] 粒度错了金额也会错——这就是扇出（fan-out）：下单金额在订单粒度求和是 ¥170，把订单、明细、支付三张表直接连起来再 `SUM(orders.booked_amount)`，A123 的 2 条明细与 2 笔支付组合成 4 行，结果变成 ¥530（0.8 · active）
- [[semantic-layer-c03]] 语义模型要说清五件事——数据从哪来、一行代表什么、字段怎么暴露、表怎么连、度量怎么算；团队的主要问题是"所有报表用同一个指标口径"时，先把聚合粒度和统一视图或语义模型做好，本体帮不上这个忙；一张带说明的视图也能答好这一层的问题（0.7 · active）
- [[semantic-layer-c04]] "语义模型 / 语义层"的所指在微软语境内外不同——微软语境指 Power BI / Fabric 的一类项目（2023 年 11 月前叫数据集，底层是 Analysis Services 表格模型，计算用 DAX）；离开微软语境是更宽的指标层（dbt Semantic Layer / MetricFlow、Cube、Malloy、LookML）；Apache Ossie 核心规范把它写成 `datasets` / `relationships` / `fields` / `metrics` 四块（0.75 · active）
- [[semantic-layer-c05]] 语义模型这一层的版图分三列——开放标准是 Ossie 核心规范（含查询语义草案）；开源实现有 dbt MetricFlow（Apache-2.0）、Cube Core、Malloy；Fabric 上是 Power BI 语义模型（DAX）与语义视图（预览）——语义视图的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体（0.75 · active）
- [[semantic-layer-c06]] OntologyBench 把语义层算进企业本体的三层之一（S 层：文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值），下游实验显示 S、M 层准确比 O 层丰富更重要；但"三层"的切法各家不同——Ontology 04 的 S 层不含文件解析与整形，Fabric IQ 概览的"三个能力层"是产品架构，名字相同、切法不完全一样（0.7 · active）

**也关于本页的 Claim**（主页面在别处）

- [[a2a-protocol-c01]] A2A 补的是语义层，协议层与治理层复用微服务——它是互操作层而非新基础设施（0.75 · active）
- [[apache-ossie-c01]] Ossie 是交换格式而非逻辑语言——前身 OSI 的核心是在 BI、AI 工具之间交换语义模型，因为光统一模型结构仍不知道两个字段是不是同一业务身份，工作组才加了本体与映射两份文档；支持本体和映射的 PR 于 2026-05-29 合入，项目 2026-06-22 进入 Apache 孵化，是两条不同的时间线（0.8 · active）
- [[apache-ossie-c02]] 三份文档各管一层，映射也要分两层——语义模型的 `source` / `expression` 已经在做"物理列 → 分析字段"，映射文档做的是下一步"分析模型里的记录或字段 → 本体里的对象、身份和角色"（`concept_mappings` / `object_mappings` / `link_mappings`）；几个来源各有内部键时还需要一个对照或实体解析步骤（0.75 · active）
- [[apache-ossie-c05]] 转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Auto Ontology 双向且往返保留 ID、SQL 和原生元数据；Power BI / Fabric 语义模型双向、离线、输出 TMSL / TMDL / PBIP；Palantir 只有本体导出 → Ossie 一个方向；OWL 双向但经 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射（数据集、连接路径、指标）、没有 `rdfs:domain` 的属性也会被丢；SHACL 只从 Ossie 生成，每个实体类型变成一个 `sh:NodeShape`，多重性与 `requires` 变成属性形状上的计数（0.75 · active）
- [[enterprise-ontology-c04]] Palantir Ontology 是操作语义层而非数据库（0.8 · active）
- [[enterprise-ontology-c08]] Palantir Ontology 的四类构件分语义层与动力层——Object Type、Link Type、Interface 描述"有什么、怎么关联、有什么共性"，Action Type 与 Function 描述"能做什么、怎么变"；能读也能写，是它与 BI 语义层的根本区别（0.7 · active）
- [[enterprise-ontology-c15]] 本体和第三范式的差别在"意思写在哪里"——本体在意思上更严（类有定义和层级，关系有名字、定义、方向和约束），真正松开的是和物理存储的绑定；本体是一层按业务含义组织、与存储解耦、映射回底层数据、让下游共用一套理解的语义层（0.7 · active）
- [[enterprise-ontology-c20]] 语义模型回答"怎么算"，本体回答"是什么"——度量值是查询时按筛选条件现算的统计口径，不是实体属性；Fabric IQ 能从语义模型生成本体，但不重新实现 DAX，度量值挂到实体上成为指标（0.75 · active）
- [[enterprise-ontology-c25]] OntologyBench 按 Palantir Foundry 与 Apache Ossie 把企业本体定义成三层——O 本体层（实体、关系、继承、约束，与存储无关）、S 语义层（文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值）、M 映射层（哪列识别哪个实体、承担哪个角色）；最容易混的是"关系"与"连接"，定义放在哪和谁来执行也是两件事（0.75 · active）
- [[enterprise-ontology-c26]] 同一组数据分四问、落在四层上——"报表算几笔"是语义模型（粒度与口径）、"这笔付款对应哪张订单"是本体与映射（身份、角色、关系；哪列识别哪个对象）、"分摊了多少"是 OWL 的三元关系与身份推理、"从订单走到发票"是实例图（明确的边、先物化）；口径不统一先做语义模型，多来源多标识、角色歧义或多应用复用时本体与映射才有价值，多跳路径再看图，规则要执行先问由谁执行（0.7 · active）
- [[enterprise-ontology-c27]] 映射是本体和数据之间独立的一层，而且要分两步——语义模型的 `source` / `expression` 做"物理列 → 分析字段"，映射才做"分析模型里的记录或字段 → 本体里的对象、身份和角色"；开放标准是 R2RML / RML（Ossie 另有映射文档），开源实现如 Ontop 把 SPARQL 改写成 SQL、RMLMapper，Fabric IQ 里对应数据绑定（backing table、列映射、junction table）；几个来源各有内部键时还要一步对照或实体解析（0.7 · active）
- [[fabric-iq-c08]] 从语义模型一键生成本体的边界——表变实体类型、列变属性、已定义的关系变关系类型、DAX 度量变本体指标（公式仍由源模型维护）；生成后要手动复核实体键（尤其多键场景）、给关系类型绑定数据、重命名、整体复查，时序属性不自动建；"下单客户还是付款客户"这类角色歧义生成器不知道，要人确认；语义视图（预览）的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体（0.8 · active）

**说明本页关联的 Claim**

- [[apache-ossie]] `implements` 本页：[[apache-ossie-c01]]、[[semantic-layer-c05]]
- [[enterprise-ontology]] `part-of` 本页：[[enterprise-ontology-c15]]、[[enterprise-ontology-c20]]、[[enterprise-ontology-c25]]、[[enterprise-ontology-c26]]
- [[fabric-iq]] `contrasts` 本页：[[fabric-iq-c08]]、[[semantic-layer-c06]]
- 本页 `contrasts` [[fabric-iq]]：[[fabric-iq-c08]]、[[semantic-layer-c06]]
- 本页 `part-of` [[enterprise-ontology]]：[[enterprise-ontology-c20]]、[[enterprise-ontology-c25]]、[[enterprise-ontology-c26]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-16：/extract-knowledge 建页。`semantic-layer` 于 2026-12-06 判 HOLD（理由：库内没有专讲语义层的文章，且不能把语义层与本体等同）；12-15 《Ontology 系列 04》第一问整节讲语义模型（粒度、扇出、口径、Ossie 语义模型 YAML、开源实现对照），structural-gaps 第 1 节显示 `semantic-layer` 标签已有 3 篇文章（Ontology 01、04、LLM 能把本体建到哪一步）而无页，按 2b 伞形页规则建页。与本体的关系按 OntologyBench 的广义切法记为 `part-of`，描述里写明狭义上两者并列、不能互相替代，不恢复 [[enterprise-ontology]] 的「语义层」别名。

## 关联概念

- [[enterprise-ontology]] — `part-of` 按 OntologyBench 的广义切法是企业本体的 S 层；狭义上两者并列——语义模型管"怎么算"（粒度、连接、口径），本体管"是什么"（身份、角色、关系），不能互相替代
- [[fabric-iq]] — `contrasts` Power BI 语义模型管口径（DAX 度量），Fabric IQ 本体管实体与关系；从语义模型一键生成本体时度量变指标、公式仍归源模型，键与角色要人复核

（[[apache-ossie]] 以 `implements` 指向本页：核心规范把语义模型写成可交换的 `datasets` / `relationships` / `fields` / `metrics` 文档。）

## 来源日记

- [[Ontology系列04：语义模型、本体、映射和图]] — 第一问"报表算几笔"：粒度与口径、扇出、语义模型要说清的五件事、开放标准 / 开源实现 / Fabric 三列对照、语义视图
- [[Ontology系列02：本体能翻译成多少SQL]] — 微软语境下的语义模型与 DAX、"怎么算" vs "是什么"
- [[2026-12-14-LLM能把本体建到哪一步]] — OntologyBench 三层里的 S 层
- [[2026-12-15-周二]] — Ontology 系列 04 成文
