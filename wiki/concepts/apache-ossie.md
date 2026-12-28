---
title: "Apache Ossie"
created: "2026-12-16"
updated: "2026-12-16"
tags:
  - wiki
  - concept
  - apache-ossie
  - semantic-layer
  - ontology
  - open-standard
  - interoperability
aliases:
  - "Ossie"
  - "Open Semantic Interchange"
  - "OSI（语义交换）"
  - "Ossie 规范"
related:
  - "[[enterprise-ontology]]"
  - "[[semantic-layer]]"
  - "[[owl]]"
  - "[[fabric-iq]]"
  - "[[ontology-learning]]"
---

# Apache Ossie（开放语义交换格式）

## 摘要

Apache Ossie（孵化中）是在 BI、AI 工具之间交换**语义模型、本体和映射**的开放 YAML 格式。它的前身叫 OSI（Open Semantic Interchange），早期核心只是交换语义模型（数据集、关系、字段、度量）；光统一模型结构还不够——工具仍然要知道 `merchant_ref` 和 `order_no` 是不是同一个业务身份——所以工作组加了本体文档和映射文档。它是交换格式，不是逻辑语言：约束建立在函数依赖和逻辑表达式上，写法接近关系建模与对象角色建模（ORM），接收方决定怎么执行；[[owl]] 则有形式语义、约束参与推理。

现实问题是版本：唯一正式发布的是 `0.1.1`（2025-12-11），开发草案 `0.3.0.dev0` 带了一批不兼容改名，而各家实现停在不同位置，"都支持 Ossie"不等于能直接互换。配套的 ossie-converters 仓库把 dbt、Cube、Snowflake、Power BI、NVIDIA、Palantir、OWL、SHACL 等几十种实现接到同一格式上，但方向和损失并不对称。它在企业本体里的位置见 [[enterprise-ontology]]，语义模型这一层见 [[semantic-layer]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[apache-ossie-c01]] Ossie 是交换格式而非逻辑语言——前身 OSI 的核心是在 BI、AI 工具之间交换语义模型，因为光统一模型结构仍不知道两个字段是不是同一业务身份，工作组才加了本体与映射两份文档；支持本体和映射的 PR 于 2026-05-29 合入，项目 2026-06-22 进入 Apache 孵化，是两条不同的时间线（可用 · active）
- [[apache-ossie-c02]] 三份文档各管一层，映射也要分两层——语义模型的 `source` / `expression` 已经在做"物理列 → 分析字段"，映射文档做的是下一步"分析模型里的记录或字段 → 本体里的对象、身份和角色"（`concept_mappings` / `object_mappings` / `link_mappings`）；几个来源各有内部键时还需要一个对照或实体解析步骤（已验证 · active）
- [[apache-ossie-c03]] Ossie 的约束建立在函数依赖与逻辑表达式上——`ManyToOne` 表示"至多一个"（每个订单至多一个下单日，多张订单可同一天下单），要求"每个都有"得另加存在性约束 `requires`；三元以上关系表示前 n−1 个角色决定第 n 个；官方验证器会提示 `requires` 和 `derived_by` 里的表达式不做语法检查，这类表达式跨工具怎么执行曾在规范仓库专门讨论（可用 · active）
- [[apache-ossie-c04]] 版本碎片——唯一正式版是 `0.1.1`（2025-12-11）；开发草案 `0.3.0.dev0` 写明没有 0.2.0 正式版、声明 `0.2.0.dev0` 的文档都要改成 `0.3.0.dev0`，并带一批不兼容修改（`custom_extensions` → `nonportable_extensions`、表达式 `dialects` → `nonportable_dialects`、一份文档只放一个模型、`semantic_model` 数组移除）；而 Snowflake 语义视图返回 `0.1.1`、Fabric 语义视图与 OntologyBench 用 `0.2.0.dev0`、Microsoft 转换器跟到 `0.3.0.dev0`——"都支持 Ossie"不等于能直接互换，接之前先对版本（可用 · active）
- [[apache-ossie-c05]] 转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Auto Ontology 双向，NVIDIA 往返保留 ID、SQL 和原生元数据，Cube 把无对应字段的原生特性存进扩展字段，dbt 不承诺无损；Power BI / Fabric 语义模型双向、离线、输出 TMSL / TMDL / PBIP；Palantir 只有本体导出 → Ossie 一个方向；OWL 双向但经 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射（数据集、连接路径、指标）；SHACL 只从 Ossie 生成，每个实体类型变成一个 `sh:NodeShape`，多重性与 `requires` 变成属性形状上的计数（可用 · active）
- [[apache-ossie-c06]] 与 OWL 互转保住的是信息、不是推理——FOAF 导入示例把 `owl:Person` 写成 `EntityType`，用 IRI 连回来源，把 `owl:equivalentClass` 的原文存进 `annotations`（支持注释的 PR 于 2026-11-19 合入）；等价类推理要由能解释这条公理的工具来做，Ossie 文档本身不执行（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[enterprise-ontology-c25]] OntologyBench 按 Palantir Foundry 与 Apache Ossie 把企业本体定义成三层——O 本体层（实体、关系、继承、约束，与存储无关）、S 语义层（文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值）、M 映射层（哪列识别哪个实体、承担哪个角色）；最容易混的是"关系"与"连接"，定义放在哪和谁来执行也是两件事（可用 · active）
- [[enterprise-ontology-c27]] 映射是本体和数据之间独立的一层，而且要分两步——语义模型的 `source` / `expression` 做"物理列 → 分析字段"，映射才做"分析模型里的记录或字段 → 本体里的对象、身份和角色"；开放标准是 R2RML / RML（Ossie 另有映射文档），开源实现如 Ontop 把 SPARQL 改写成 SQL、RMLMapper，Fabric IQ 里对应数据绑定（backing table、列映射、junction table）；几个来源各有内部键时还要一步对照或实体解析（待验证 · active）
- [[enterprise-ontology-c28]] 同叫"约束"，四处执行者各不相同——OWL 公理参与开放世界推理（`hasKey` 合并同键对象、单值属性两个不同值才不一致，缺一条链接不报错）；SHACL 是封闭世界校验（`sh:minCount 1` 列出缺填记录）；Ossie 的 `requires` / `derived_by` 是交换时带着的表达式，由接收方决定怎么执行；Fabric IQ 的业务规则是给 Agent 读的自然语言，平台不执行；数据库 `UNIQUE` 则是写入时拒绝——三家写法不同，是因为 OWL 2 是逻辑语言、Ossie 是交换格式、Fabric IQ 是产品（可用 · active）
- [[fabric-iq-c07]] 新版本体的键只能是单值、一张表只能有一种绑定用途——`keyProperty` 只能写一个属性（规范写明 scalar and singular），复合身份要在上游生成稳定键；同一张表不能既是某个实体的 backing table、又是关系的 junction table，否则报 `BackingTableBoundMoreThanOnce`；要在关系上保留属性（如分摊金额），就把中间表做成实体，用两条有向关系连两端（可用 · active）
- [[owl-c09]] OWL 的属性只有二元——"付款、发票、金额"这样的三元关系按 W3C 多元关系模式引入一个中间类（`PaymentAllocation`），用三条属性表达三个角色，再用 `hasKey` 声明复合身份；OWL 2 适合做 O 层（形式语义、一致性检查、推隐含关系），它不管指标口径（仍由 SQL、DAX 或语义模型定义），也不管数据从哪来（关系表到 RDF 的映射另配，如 W3C 的 R2RML）（可用 · active）
- [[semantic-layer-c05]] 语义模型这一层的版图分三列——开放标准是 Ossie 核心规范（含查询语义草案）；开源实现有 dbt MetricFlow（Apache-2.0）、Cube Core、Malloy；Fabric 上是 Power BI 语义模型（DAX）与语义视图（预览）——语义视图的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[owl]]：[[apache-ossie-c01]]、[[apache-ossie-c03]]、[[apache-ossie-c06]]、[[owl-c09]]
- 本页 `implements` [[semantic-layer]]：[[apache-ossie-c01]]、[[semantic-layer-c05]]
- 本页 `part-of` [[enterprise-ontology]]：[[apache-ossie-c02]]、[[enterprise-ontology-c28]]
- [[fabric-iq]] `uses` 本页：[[fabric-iq-c07]]
- [[owl]] `contrasts` 本页：[[apache-ossie-c01]]、[[apache-ossie-c03]]、[[apache-ossie-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c05）
- 2026-12-16：/extract-knowledge 建页。12-15 loop-harvest 曾倾向 HOLD（孵化期项目、接近产品名先例），本次判定它是 OWL 同级的开放标准而非产品（Apache 孵化、Snowflake / dbt / Microsoft / NVIDIA / Palantir 多家转换器），且《Ontology 系列 04》对格式、约束、版本、转换器四方面都有定义与一手验证，建页并把版本碎片与转换器版图两条从 [[enterprise-ontology]] 的线索移到本页。issue #361 文章写"还在讨论"，2026-12-16 查看已关闭，已在 Claim 里注明。

## 关联概念

- [[enterprise-ontology]] — `part-of` 子项：跨工具交换本体与映射文档的开放格式；本体层写法接近关系建模与 ORM，约束不参与推理
- [[semantic-layer]] — `implements` 核心规范把语义模型写成可交换的 `datasets` / `relationships` / `fields` / `metrics` 文档
- [[owl]] — `contrasts` OWL 是有形式语义的逻辑语言、开放世界、键与基数参与推理；Ossie 是交换格式、约束是函数依赖与表达式、由接收方执行；经 LinkML 互转会丢推导规则与映射

（[[fabric-iq]] 以 `uses` 指向本页：语义视图 YAML 基于 Ossie 0.2.0.dev0 子集、Microsoft 转换器双向互转；[[ontology-learning]] 的 OntologyBench 把三层企业本体存成 Ossie 的三份 YAML。）

## 来源日记

- [[Ontology系列04：语义模型、本体、映射和图]] — 来历与定位、三份文档与两层映射、函数依赖式约束、版本碎片、转换器版图、FOAF 导入
- [[2026-12-14-LLM能把本体建到哪一步]] — OntologyBench 用 Ossie 0.2.0.dev0 存三层本体
- [[2026-12-15-周二]] — Ontology 系列 04 成文
