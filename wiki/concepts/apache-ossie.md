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

### Claim: Ossie 是交换格式而非逻辑语言——前身 OSI 的核心是在 BI、AI 工具之间交换语义模型，因为光统一模型结构仍不知道两个字段是不是同一业务身份，工作组才加了本体与映射两份文档；支持本体和映射的 PR 于 2026-05-29 合入，项目 2026-06-22 进入 Apache 孵化，是两条不同的时间线
- **ID**：apache-ossie-c01
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：开放规范与项目记录
- **复核**：2026-12-16 核对——依据：GitHub API apache/ossie PR #133 "Add support for ontologies and schema mappings from semantic models to ontologies" `merged_at: 2026-05-29`；Apache Incubator 项目页 https://incubator.apache.org/projects/ossie.html "2026-06-22 Project enters incubation"，页面仍写原名 Open Semantic Interchange

> 三份文档分别回答三个问题：语义模型管数据从哪来、一行代表什么、表怎么连、度量怎么算；本体管业务概念、对象身份、角色、关系和约束；映射管分析模型里的哪条记录或字段识别本体里的哪个对象、承担哪个角色。OWL 回答的是"给定这些事实和公理，还能推出什么、有没有矛盾"（见 [[owl]]）；Fabric IQ 是产品，三个能力层"通过两个核心 item 交付"（见 [[fabric-iq]]）。

### Claim: 三份文档各管一层，映射也要分两层——语义模型的 `source` / `expression` 已经在做"物理列 → 分析字段"，映射文档做的是下一步"分析模型里的记录或字段 → 本体里的对象、身份和角色"（`concept_mappings` / `object_mappings` / `link_mappings`）；几个来源各有内部键时还需要一个对照或实体解析步骤
- **ID**：apache-ossie-c02
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验（作者三份文件经官方验证器 `0.3.0.dev0` 验证通过）

> 文章示例：真实源列 `txn_id` 先在语义模型里暴露成 `payments.payment_id`，映射再用它识别 `Payment`；`merchant_order_ref` 指向按订单编号识别的 `Order(A123)`。映射文档用 `semantic_model_ref` 和 `ontology_ref` 引用另外两份文档。本体文档里一条关系写在第一个角色的概念下（`Payment.order`），`identify_by` 引用关系声明身份，`verbalizes` 给出人能读懂的说法。这和 [[enterprise-ontology]] "统一 ID 是本体的前提，不是本体的产物"一条对得上：Ossie 把实体解析留在映射之前。

### Claim: Ossie 的约束建立在函数依赖与逻辑表达式上——`ManyToOne` 表示"至多一个"（每个订单至多一个下单日，多张订单可同一天下单），要求"每个都有"得另加存在性约束 `requires`；三元以上关系表示前 n−1 个角色决定第 n 个；官方验证器会提示 `requires` 和 `derived_by` 里的表达式不做语法检查，这类表达式跨工具怎么执行曾在规范仓库专门讨论
- **ID**：apache-ossie-c03
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.7
- **状态**：active
- **证据类型**：开放规范 + 实测经验（验证器提示）
- **复核**：2026-12-16 核对——依据：apache/ossie issue #361 "Ontology expression language: semantics and interoperability considerations"，2026-12-16 查看状态为 closed（文章成文时写"还在讨论"，结论以仓库当前讨论为准）

> 这与 OWL 的差别是：OWL 的基数和键会参与推理（见 [[owl]] 的 `hasKey` 身份推理），Ossie 的多重性与 `requires` 是交换时带着的声明，谁来校验、怎么校验由接收方定——SHACL 转换器把它们变成属性形状上的计数（见下面转换器一条）。

### Claim: 版本碎片——唯一正式版是 `0.1.1`（2025-12-11）；开发草案 `0.3.0.dev0` 写明没有 0.2.0 正式版、声明 `0.2.0.dev0` 的文档都要改成 `0.3.0.dev0`，并带一批不兼容修改（`custom_extensions` → `nonportable_extensions`、表达式 `dialects` → `nonportable_dialects`、一份文档只放一个模型、`semantic_model` 数组移除）；而 Snowflake 语义视图返回 `0.1.1`、Fabric 语义视图与 OntologyBench 用 `0.2.0.dev0`、Microsoft 转换器跟到 `0.3.0.dev0`——"都支持 Ossie"不等于能直接互换，接之前先对版本
- **ID**：apache-ossie-c04
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]、[[2026-12-14-LLM能把本体建到哪一步]]（OntologyBench 用 `0.2.0.dev0` 与 `custom_extensions`）
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.7
- **状态**：active
- **证据类型**：开放规范（时效性强，版本会很快变化）
- **复核**：2026-12-16 核对——依据：核心规范 Version History https://github.com/apache/ossie/blob/main/core-spec/spec.md ："0.1.1 (2025-12-11): Initial release"；"0.3.0.dev0 (Unreleased) … Replaces 0.2.0.dev0: there is no 0.2.0 release … Breaking: custom_extensions is renamed to nonportable_extensions … dialects … renamed to nonportable_dialects … each standalone document contains one model directly at the root; the semantic_model array is removed"；Microsoft 转换器 README https://github.com/apache/ossie-converters/blob/main/microsoft/README.md ："The converter targets Ossie 0.3.0.dev0"，并接受 Snowflake Semantic Views 返回的 "0.1.1 document with one model in a semantic_model array"；Fabric 语义视图 YAML 参考示例声明 `version: 0.2.0.dev0`

> 0.3.0.dev0 还改了表达式语义（`DATEDIFF` 按边界计数、`ROUND` 半远离零、`/` 为真除法、`DAYOFWEEK` 按 ISO 8601）和名字解析（度量与键引用数据集字段而不是源列），这些都会让旧版文档在新实现上算出不同结果。GitHub Releases 页没有发布记录，版本以规范内的 Version History 为准。

### Claim: 转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Auto Ontology 双向且往返保留 ID、SQL 和原生元数据；Power BI / Fabric 语义模型双向、离线、输出 TMSL / TMDL / PBIP；Palantir 只有本体导出 → Ossie 一个方向；OWL 双向但经 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射（数据集、连接路径、指标）、没有 `rdfs:domain` 的属性也会被丢；SHACL 只从 Ossie 生成，每个实体类型变成一个 `sh:NodeShape`，多重性与 `requires` 变成属性形状上的计数
- **ID**：apache-ossie-c05
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：开源项目文档（时效性强）
- **复核**：2026-12-16 核对——依据：ossie-converters 仓库顶层 40 余个目录（dbt、cube、snowflake、databricks、tableau、microsoft、nvidia、palantir、linkml、owl、rdfs、shacl、salesforce、thoughtspot 等）；owl/README："Both directions go through LinkML … `derived_by` rules and `ontology_mappings` (datasets, join paths, metrics) are dropped … A property with no `rdfs:domain` is dropped"；shacl/README："Each entity type becomes a `sh:NodeShape` … property shape with counts and range derived from the multiplicity, `requires`, and the role's concept"；palantir/README 只有 `palantir_to_ossie` 一个模块；nvidia/README："Auto Ontology → Ossie → Auto Ontology round trip"，导入时把原生文档整个嵌进 `NVIDIA_AUTO_ONTOLOGY` 扩展以保住往返；microsoft/README："Power BI output is available as a TMSL model.bim mapping, a TMDL document, or the split TMDL semantic model folder of a Power BI project (PBIP). The conversion is offline"

> 看方向和损失，比看"支持列表"更能说明一件事能不能接：OWL 方向丢的正是 Ossie 独有的推导规则和映射层，所以 Ossie → OWL 只能把 O 层带过去；SHACL 只出不进，是把 Ossie 的声明翻成封闭世界校验。各层之间的转换不对称，是因为三种表达本来就不在同一层（见 [[enterprise-ontology]] "同叫约束、执行者不同"一条）。

### Claim: 与 OWL 互转保住的是信息、不是推理——FOAF 导入示例把 `owl:Person` 写成 `EntityType`，用 IRI 连回来源，把 `owl:equivalentClass` 的原文存进 `annotations`（支持注释的 PR 于 2026-11-19 合入）；等价类推理要由能解释这条公理的工具来做，Ossie 文档本身不执行
- **ID**：apache-ossie-c06
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：开放规范与项目记录
- **复核**：2026-12-16 核对——依据：GitHub API apache/ossie PR #146 "Ontology: Add annotations (e.g. for OWL import)" `merged_at: 2026-11-19`；示例文件 https://github.com/apache/ossie/blob/main/examples/foaf_owl_import.yaml

> 这和 [[owl]] "推理机可以把推论预先物化"一条是一对：OWL 一侧靠推理机把 `equivalentClass` 之类的公理算成事实，Ossie 一侧只负责把公理原文带着走。要在接收方恢复推理，接收方得自己是 OWL 工具。

## 冲突与演进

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
