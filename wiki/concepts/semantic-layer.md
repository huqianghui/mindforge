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

### Claim: 语义模型先要说清"数的是什么"——同一个问题按行数、按订单数答案不同；`COUNT(*) FILTER` 数的是符合条件的行，只有一行一单时才能直接读成订单数，按订单号去重的 `COUNT(DISTINCT)` 才是订单数
- **ID**：semantic-layer-c01
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验（作者在 SQLite 上实算）+ 理论

> 例子：订单 A123 有两笔成功扣款（P10 ¥80、P11 ¥40），B456 只有一次失败的尝试。"按下单日统计至少有一笔成功扣款的订单数"，12 月 1 日的答案是 1——把订单和支付连起来、按成功状态过滤得到 2 行，对订单号去重之后才是 1。部分扣款也满足条件，所以指标名用 `orders_with_captured_payment` 比"已付款订单"更准确。Ossie 首页示例指标 `paid_orders` 写的是 `COUNT(*) FILTER (WHERE source.paid)`，数的是行。文章示例写成 `COUNT(DISTINCT orders.order_id) FILTER (WHERE payments.status = 'CAPTURED')`。

### Claim: 粒度错了金额也会错——这就是扇出（fan-out）：下单金额在订单粒度求和是 ¥170，把订单、明细、支付三张表直接连起来再 `SUM(orders.booked_amount)`，A123 的 2 条明细与 2 笔支付组合成 4 行，结果变成 ¥530
- **ID**：semantic-layer-c02
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验（作者在 SQLite 上实算）

> A123 下单金额 ¥120、B456 ¥50，订单粒度合计 ¥170。直连后 A123 那一行被复制成 2 × 2 = 4 行，120 × 4 + 50 = 530。语义模型里写明每张表的粒度（`One row per order`）、主键和关系基数（`payments → orders` 是 `ManyToOne`），度量在正确的粒度上定义，就是为了挡住这类错误。与 agentgateway 一篇里网关"扇出"（一个请求分发到多个后端）是两个不同含义。

### Claim: 语义模型要说清五件事——数据从哪来、一行代表什么、字段怎么暴露、表怎么连、度量怎么算；团队的主要问题是"所有报表用同一个指标口径"时，先把聚合粒度和统一视图或语义模型做好，本体帮不上这个忙；一张带说明的视图也能答好这一层的问题
- **ID**：semantic-layer-c03
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（作者判断，附实例）

> Ossie 语义模型文档对应这五件事：`datasets` 的 `source` 与 `description`（从哪来、一行代表什么）、`fields` 的 `expression`（字段怎么暴露，真实源列 `order_no` 暴露成 `order_id`）、`relationships` 的两端列与 `cardinality`（表怎么连）、`metrics` 的 `expression`（度量怎么算）。普通视图定义查询，物化视图保存结果，说明文字写清口径——这一问不需要本体。对单表、单报表引入一个只有 `Order` 和日期的本体，收益通常有限；多个来源、同一实体多种标识、角色歧义、多个应用和 Agent 复用同一套定义，本体和映射才开始有价值（四层何时需要哪层见 [[enterprise-ontology]]）。

### Claim: "语义模型 / 语义层"的所指在微软语境内外不同——微软语境指 Power BI / Fabric 的一类项目（2023 年 11 月前叫数据集，底层是 Analysis Services 表格模型，计算用 DAX）；离开微软语境是更宽的指标层（dbt Semantic Layer / MetricFlow、Cube、Malloy、LookML）；Apache Ossie 核心规范把它写成 `datasets` / `relationships` / `fields` / `metrics` 四块
- **ID**：semantic-layer-c04
- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]、[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-05
- **最近更新**：2026-12-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务 + 开放规范
- **复核**：2026-12-16 核对——依据：Apache Ossie 核心规范 0.3.0.dev0 https://github.com/apache/ossie/blob/main/core-spec/spec.md 顶层对象为 `datasets`、`relationships`、`metrics`（字段在 dataset 下），0.1.1 版本说明列"Core semantic model structure / datasets, relationships, fields, and metrics / Multi-dialect metric expressions"

> 度量值是查询时按筛选条件现算的统计口径（华东区上月故障率），不是某个实体自己的属性（额定功率）；它不只给 Power BI 报表用，Excel、XMLA 工具、Fabric notebook、data agent 与本体都能读。语义模型与本体的分工（"怎么算" vs "是什么"、Fabric IQ 从语义模型生成本体但不重新实现 DAX）记在 [[enterprise-ontology]]。Ossie 的来历与版本见 [[apache-ossie]]。

### Claim: 语义模型这一层的版图分三列——开放标准是 Ossie 核心规范（含查询语义草案）；开源实现有 dbt MetricFlow（Apache-2.0）、Cube Core、Malloy；Fabric 上是 Power BI 语义模型（DAX）与语义视图（预览）——语义视图的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体
- **ID**：semantic-layer-c05
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务（预览功能，时效性强）
- **复核**：2026-12-16 核对——依据：Semantic views (preview) 概览 https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-overview ："It uses an open YAML format based on Apache Ossie (incubating). Fabric supports selected constructs"；"publishing a view creates a read-only Direct Lake on OneLake semantic model for DAX execution"；限制一节 "XMLA endpoint access and creating ontologies from the generated model aren't supported"；YAML 参考 https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-yaml-reference 示例声明 `version: 0.2.0.dev0`，并写明 "supported constructs, file composition, and expression requirements differ from the Apache Ossie core specification"

> 语义视图只在 lakehouse 里建，定义文件存 OneLake，视图的 YAML 是事实来源、生成的模型只读。它说明微软在语义模型这一层接的是 Ossie，但接的是旧草案的子集——Ossie 规范已写明没有 0.2.0 正式版、声明 `0.2.0.dev0` 的文档都要改成 `0.3.0.dev0`，版本碎片见 [[apache-ossie]]。本体一侧的 Fabric IQ 怎么从 Power BI 语义模型生成本体见 [[fabric-iq]]。

### Claim: OntologyBench 把语义层算进企业本体的三层之一（S 层：文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值），下游实验显示 S、M 层准确比 O 层丰富更重要；但"三层"的切法各家不同——Ontology 04 的 S 层不含文件解析与整形，Fabric IQ 概览的"三个能力层"是产品架构，名字相同、切法不完全一样
- **ID**：semantic-layer-c06
- **来源**：[[2026-12-14-LLM能把本体建到哪一步]]、[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-16
- **置信度**：0.7
- **状态**：active
- **证据类型**：实验论文（定义与结果）+ 判断（切法对照）

> OntologyBench 的 S 层把原始数据湖需要的解析规则、非等值连接、编码含义、条件映射放在 Ossie 的 `custom_extensions` 下（该论文引用的是 `0.2.0.dev0` 草案）；"自建本体无显著收益且会负迁移、核验本体人人受益"的结论见 [[ontology-learning]]。Fabric IQ 概览说三个能力层"通过两个核心 item 交付"：本体（预览）和语义模型——OneLake 是数据底座，Power BI 语义模型承载分析和度量，本体提供实体、属性、关系、规则和源绑定。读到"三层"时先问是哪一家的切法。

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
