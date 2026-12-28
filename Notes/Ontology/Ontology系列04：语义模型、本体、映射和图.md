---
title: Ontology 系列 04：语义模型、本体、映射和图
description: 用同一组订单、支付和发票分摊数据，分开看语义模型、本体、映射和实例图各自回答什么问题。语义模型管粒度和指标口径，本体管对象身份、角色和关系，映射管哪列识别哪个对象，图管实例之间怎么走。OWL 2 是有形式语义的逻辑语言，开放世界、只有二元属性；Apache Ossie 是跨工具交换语义模型、本体和映射的 YAML 格式，约束靠函数依赖与表达式；Fabric IQ 用语义模型和本体两个产品 item 交付，本体规则是自然语言、平台不执行。社区实现按层各有分工，Ossie 转换器把 dbt、Cube、Power BI、Palantir、OWL、SHACL 接到同一格式上，但各家支持的版本从 0.1.1 到 0.3.0.dev0 不等，OWL 方向的转换会丢掉推导规则和映射。
created: 2026-12-15
tags:
  - ontology
  - semantic-layer
  - apache-ossie
  - owl
  - fabric-iq
  - graph
  - shacl
---

# Ontology 系列 04：语义模型、本体、映射和图

> [!IMPORTANT]
> **2026-12-28 复核更正**：第五节转换器版图里，"往返一圈 ID、SQL 和原生元数据都保留"只对 NVIDIA Auto Ontology 成立。按 [ossie-converters](https://github.com/apache/ossie-converters) 当前说明，Cube 是把没有对应字段的原生特性存进扩展字段，dbt 转换器不承诺无损往返；OWL 一侧没有 `rdfs:domain` 的属性现在会归入一个额外的 Thing 实体类型，不再直接丢掉。整体"转换不对称"的判断不变。

[上一篇](Ontology系列03：Fabric-IQ新版本体做什么、不做什么.md)对着文档看了 Fabric IQ 新版本体的边界。这篇换一个角度：拿一组小到能手算的数据，分别问四个问题，看语义模型、本体、映射和实例图各自负责哪一个，再看 OWL 2、Apache Ossie 和 Fabric IQ 为什么会用不同的方式表达它们，最后和社区里的实现对照一遍。

起点是一个很普通的问题：**同一笔订单有两笔成功扣款，报表该算几笔？** 接着追问：**这笔付款对应哪一笔订单，给哪张发票分摊了多少钱？**

## 一组数据

三个来源共享一个稳定的业务订单号，支付来源只有一个，金额都是人民币。`Payment` 是一次支付尝试，成功和失败都算。

| 订单 | 下单日期 | 下单金额 | 明细 | 支付尝试 |
| --- | --- | ---: | --- | --- |
| A123 | 12 月 1 日 | ¥120 | 第 1 行 2 件，第 2 行 1 件 | P10 于 12 月 2 日成功扣款 ¥80，P11 于 12 月 3 日成功扣款 ¥40 |
| B456 | 12 月 1 日 | ¥50 | 第 1 行 1 件 | P12 于 12 月 2 日尝试扣款 ¥50，失败 |

再加一步：P10 给发票 I01 分摊 ¥80，P11 给 I02 分摊 ¥40。一条分摊代表某个"付款 + 发票"组合的汇总金额。

四个问题分别落在四层上，先看全貌，下面逐个展开：

![同一组订单数据，四层各回答一个问题|900](../../asset/ontology-four-layers-one-order-2026-12-15.svg)

文中的四份示例文件放在 [examples/ontology-04](examples/ontology-04/) 下：Ossie 的语义模型、本体、映射三份，和一份 OWL 2 Turtle。三份 Ossie 文件用官方验证器（规范 `0.3.0.dev0`）验证通过；OWL 文件用 HermiT 推理机检查过。下文的数字也都在 SQLite 上算过。

## 第一问：报表算几笔——语义模型

"按下单日统计至少有一笔成功扣款的订单数"，12 月 1 日的答案是 **1**：A123 有两笔成功扣款，但只算一张订单；B456 只有失败的尝试，不算。部分扣款也满足条件，所以指标名用 `orders_with_captured_payment` 比"已付款订单"更准确。

关键在于**数的是什么**。把订单和支付连起来、按成功状态过滤，得到的是 2 行；对订单号去重之后才是 1。Ossie 首页的示例指标 `paid_orders` 写的是 `COUNT(*) FILTER (WHERE source.paid)`，数的是符合条件的行，只有一行一单时才能直接读成订单数。

粒度错了，金额也会错。下单金额在订单粒度求和是 **¥170**；如果把订单、明细、支付三张表直接连起来再 `SUM(orders.booked_amount)`，A123 的 2 条明细和 2 笔支付组合成 4 行，结果会算成 **¥530**。这就是扇出（fan-out）。

语义模型要说清的正是这些：数据从哪来、一行代表什么、字段怎么暴露、表怎么连、度量怎么算。Ossie 里写成这样（节选自 `sales_analytics.ossie.yaml`）：

```yaml
datasets:
  - name: orders
    source: sales.public.orders
    description: One row per order. The amount is the amount booked on the order.
    primary_key: [order_id]
    fields:
      - name: order_id
        expression: {sql: order_no}
relationships:
  - name: payments_to_orders
    from: payments
    to: orders
    from_columns: [merchant_order_ref]
    to_columns: [order_id]
    cardinality: ManyToOne
metrics:
  - name: orders_with_captured_payment
    expression:
      sql: "COUNT(DISTINCT orders.order_id) FILTER (WHERE payments.status = 'CAPTURED')"
```

这一问用一张带说明的视图也能答好。普通视图定义查询，物化视图保存结果，说明文字写清口径。**如果团队的主要问题是让所有报表用同一个指标口径，先把聚合粒度和统一的视图或语义模型做好**，本体帮不上这个忙。

## 第二问：这笔付款对应哪张订单——本体与映射

报表算对了，问题就变成"是什么"：

- `Payment` 和 `Order` 是两种不同的东西，不是同一张宽表的两组列；
- A123 和 B456 都有"第 1 行"，所以 `OrderLine` 要按"所属订单 + 行号"识别；
- A123 的下单日属于 `Order`，P10 的处理日属于 `Payment`，两个"日期"是两条不同的关系；
- P12 有支付记录，处理结果是失败——它仍然是一次 `Payment`。

这些是**本体**要声明的：业务概念、对象身份、角色、关系，以及适用的约束。Ossie 的本体文档（节选自 `sales.ontology.yaml`）：

```yaml
concepts:
  - name: Payment
    type: EntityType
    description: A payment attempt, whether captured or failed.
    identify_by: [payment_number]
    requires: ["Payment.order"]
    relationships:
      - name: payment_number
        roles: [{concept: String}]
        multiplicity: OneToOne
        verbalizes: ["{Payment} 的交易编号为 {String}"]
      - name: order
        roles: [{concept: Order}]
        multiplicity: ManyToOne
        verbalizes: ["{Payment} 对应 {Order}"]
```

几个读法：

- `relationships` 下的 `- name: payment_number` 就是一条关系声明，完整名叫 `Payment.payment_number`；按约定，第一个角色由声明它的概念 `Payment` 担任，第二个角色是内置值类型 `String`，`verbalizes` 给出人能读懂的说法；
- `identify_by: [payment_number]` 引用这条关系，表示用交易编号识别一次支付；
- `ManyToOne` 的意思是"至多一个"：每个订单**至多**一个下单日，多张订单可以同一天下单。要求每个订单**都有**日期，得另加存在性约束（这里用 `requires`）。对三元以上的关系，它表示前 n−1 个角色决定第 n 个；
- 官方验证器会提示 `requires` 和 `derived_by` 里的表达式没有做语法检查——这类表达式在不同工具之间怎么执行，规范还在讨论（[issue #361](https://github.com/apache/ossie/issues/361)）。

本体只说"支付对应一张订单"，没说数据里哪一列表达这件事。这是**映射**的工作（节选自 `sales.mapping.yaml`）：

```yaml
semantic_model_ref: {name: sales_analytics, iri: ./sales_analytics.ossie.yaml}
ontology_ref: {name: sales_ontology, iri: ./sales.ontology.yaml}
concept_mappings:
  - concept: Payment
    object_mappings:
      - expression: payments.payment_id
    link_mappings:
      - object_mapping: {expression: payments.payment_id}
        children:
          - relationship: order
            object_mapping: {concept: Order, expression: payments.merchant_order_ref}
```

真实源列 `txn_id` 先在语义模型里暴露成 `payments.payment_id`，映射再用它识别 `Payment`；`merchant_order_ref` 指向按订单编号识别的 `Order(A123)`。要分清两层映射：语义模型的 `source` 和 `expression` 已经在做"物理列 → 分析字段"；这里说的映射是下一步，"分析模型里的记录或字段 → 本体里的对象、身份和角色"。如果几个来源各有自己的内部键，还需要一个对照或实体解析的步骤。

[OntologyBench](../../paper/2026-12-14-LLM能把本体建到哪一步.md) 也把企业本体分成 S、M、O 三层，但它的 S 还包括文件怎么解析、怎么整形；Fabric IQ 概览里的"三层"是产品架构，和这里只部分对应。名字相同，切法不完全一样。

## 第三问：分摊了多少——OWL 2 的写法

"P10 给 I01 分摊 80 元"是一个三元关系：付款、发票、金额。OWL 的属性只有二元，所以按 W3C 的多元关系模式，引入一个 `PaymentAllocation` 类，用三条属性表达三个角色（节选自 `sales.owl.ttl`）：

```turtle
:PaymentAllocation a owl:Class ;
    owl:hasKey ( :allocationPayment :allocationInvoice ) ;
    rdfs:subClassOf
        [ a owl:Restriction ; owl:onProperty :allocationPayment ; owl:someValuesFrom :Payment ],
        [ a owl:Restriction ; owl:onProperty :allocationInvoice ; owl:someValuesFrom :Invoice ] .

:allocationAmount a owl:DatatypeProperty, owl:FunctionalProperty ;
    rdfs:domain :PaymentAllocation ; rdfs:range xsd:decimal .

:P10-I01 a owl:NamedIndividual, :PaymentAllocation ;
    :allocationPayment :P10 ; :allocationInvoice :I01 ; :allocationAmount 80.00 .
```

`owl:hasKey` 声明"付款 + 发票"是复合身份，`FunctionalProperty` 声明金额至多一个值。和数据库的 `UNIQUE` 不同，**`hasKey` 会产生身份推理**：两个不同的 IRI，只要键值相同，推理机就认为它们是同一个对象。我用 HermiT 跑了四种情况：

- 原样例：一致；
- 再加一条 `P10-I01-dup`，键相同、金额同为 80：一致——两个名字被认作同一个分摊；
- 键相同、金额一个 80 一个 81：**不一致**——合并后的对象有了两个不同的单值金额；
- 加一笔没有写订单的支付 `P13`：**仍然一致**。

最后一条最容易误会。本体声明了"每笔支付都关联某个订单"，但缺了这条链接，推理机并不报错——开放世界里，这个值可以存在，只是还没写出来。**公理的存在性和现有数据的完整性要分开看**：要列出缺填的记录，在 RDF 上用 SHACL 的 `sh:minCount 1`，在源数据上写一条 SQL 校验。数据库写入时的 `UNIQUE` 和 OWL 的身份推理各有用途，不能互相替代。

OWL 2 适合做 O 层：它有明确的形式语义，推理机能检查一致性、推出隐含关系（详见 [OA-RAG 那篇](../../paper/2026-12-14-OA-RAG.md)）。它不管指标口径——那仍然由 SQL、DAX 或语义模型定义；它也不管数据从哪来——关系表到 RDF 的映射要另配，比如 W3C 的 R2RML。

## 第四问：从订单走到发票——实例图

最后一个问题是一条路径：从 `Order(A123)` 经 `Payment(P10)` 和分摊 `P10-I01` 走到 `Invoice(I01)`，分摊节点上带着金额。这类查询要求实例之间的关系是明确的边，和"报表指标怎么算"是两回事。

在 Fabric IQ 里，这一步落在本体的**数据绑定**和**图物化**上。五个实体 `Order`、`OrderLine`、`Payment`、`Invoice`、`PaymentAllocation` 各绑一张准备好的表，分摊用两条有向关系连到付款和发票。按新版本体的 TMDL 定义写法，分摊实体和其中一条关系是这样（未在 Fabric 工作区部署，是按 Microsoft Learn 的定义推导的建模示例）：

```tmdl
entity PaymentAllocation
	backingTable: payment_allocations
	keyProperty: AllocationKey

	property AllocationKey
		dataType: string
		backingConfiguration
			valueColumn: payment_allocations.allocation_key

	property AmountCents
		dataType: int64
		backingConfiguration
			valueColumn: payment_allocations.amount_cents

entityRelationship AllocationForPayment
	fromEntity: PaymentAllocation
	toEntity: Payment
	backingConfiguration
		relationship: rel_allocation_payment

relationship rel_allocation_payment
	fromColumn: payment_allocations.txn_id
	toColumn: payments.txn_id
```

几处和 OWL、Ossie 不一样的地方：

- **键只能是单值**。`keyProperty` 只能写一个属性，复合身份要在上游生成稳定键——这里的 `allocation_key` 编码"付款 + 发票"，`order_line_key` 编码"订单 + 行号"。金额用整数分，80 元写成 `8000`；
- **一张表只能有一种绑定用途**。关系可以直接用两端源列匹配，也可以经一张中间表（junction table）；但同一张表不能既是某个实体的 backing table、又是关系的 junction table，否则报 `BackingTableBoundMoreThanOnce`。本例要在分摊上保留金额，所以分摊表做实体；
- **图要先物化**。本体里是实体和关系类型的 schema 图；选好范围物化以后，实例数据才成为图模型里带标签的节点和边，可以做路径查询，刷新时重新载入源数据。当前预览要求实体有键、有绑定，来源是湖仓或镜像库的 Delta 表；绑定到 Power BI 语义模型、或有多张 backing table 的实体和关系，不能进图。

规则也是这样。可以把"每笔支付必须关联一笔订单"写成自然语言规则，连到 `Payment` 和支付对订单的关系上，Agent 能通过本体 MCP 的 `list_ontology_rules` 读到它；但文档明说本体**不会**拿规则去跑数据，这个工具也是只读的。缺失外键、重复分摊键，要由数据处理或校验流程来查。

## 三家为什么写法不同

放在一起看，同一件事在三处是三种写法：

- **OWL 2 是逻辑语言**。有形式语义、开放世界、属性只有二元，身份和约束都会参与推理。它回答"给定这些事实和公理，还能推出什么、有没有矛盾"；
- **Apache Ossie 是交换格式**。它的前身叫 OSI（Open Semantic Interchange），早期核心是在 BI、AI 工具之间交换语义模型。光统一模型结构还不够——工具仍然要知道 `merchant_ref` 和 `order_no` 是不是同一个业务身份——所以工作组加了本体和映射。约束建立在函数依赖和逻辑表达式上，关系挂在第一个角色的概念下面，写法接近关系建模与对象角色建模（ORM）。支持本体和映射的 [PR #133](https://github.com/apache/ossie/pull/133) 在 2026-05-29 合入，项目 2026-06-22 进入 Apache 孵化，这是两条不同的时间线；
- **Fabric IQ 是产品**。概览里说三个能力层"通过两个核心 item 交付"：本体（预览）和语义模型。OneLake 是数据底座，Power BI 语义模型承载分析和度量（DAX），本体提供实体、属性、关系、规则和源绑定，Graph、Data Agent 等 item 负责消费。从语义模型可以一键生成本体：表变实体类型、列变属性、已定义的关系变关系类型、DAX 度量变本体指标（公式仍由源模型维护）；但实体键要复核、关系要补绑定，而且一条关系到底是"下单客户"还是"付款客户"，生成器不知道，要人确认。

三者之间能转换一部分。Ossie 的 FOAF 示例把 OWL 的 `Person` 写成 `EntityType`，用 IRI 连回来源，把 `owl:equivalentClass` 的原始信息存进 `annotations`（[PR #146](https://github.com/apache/ossie/pull/146)，2026-11-19 合入）——信息保住了，但等价类推理要由能解释这条公理的工具来做。Fabric 的语义视图（预览）用的 YAML 基于 Ossie，但只支持 `0.2.0.dev0` 草案的一个子集，发布后生成只读的 Direct Lake 语义模型，由它执行 DAX；而且目前不能从这种生成的模型再建本体。

## 和社区实现对照

把四层加上约束，按"开放标准 / 开源实现 / Fabric IQ"排一遍：

| 层 | 开放标准与规范 | 开源实现（举例） | Fabric IQ |
| --- | --- | --- | --- |
| S 语义模型：粒度、连接、度量 | Ossie 核心规范（含查询语义草案） | dbt MetricFlow（Apache-2.0）、Cube Core、Malloy | Power BI 语义模型（DAX）、语义视图（预览） |
| O 本体：概念、身份、角色、关系 | OWL 2；Ossie 本体规范；LinkML 作模式语言 | Protégé 编辑；HermiT、ELK、Whelk 推理机 | 本体（预览）：实体类型、属性、关系类型 |
| M 映射：哪列识别哪个对象 | R2RML（W3C）；RML；Ossie 映射文档 | Ontop（SPARQL 改写成 SQL 的虚拟知识图谱，Apache-2.0）、RMLMapper | 数据绑定（backing table、列映射、junction table） |
| 图：实例之间怎么走 | RDF + SPARQL；ISO GQL（属性图查询） | Apache Jena、Oxigraph（RDF 库）；属性图数据库 | 本体图物化为 Graph item、GQL 查询 |
| 约束与规则 | OWL 公理（开放世界推理）；SHACL（封闭世界校验）；Ossie `requires` / `derived_by` | 推理机查一致性；SHACL 校验器；SQL 校验 | 自然语言业务规则，平台不执行 |

这张表最值得看的是最后一行：同叫"约束"，OWL 是推理、SHACL 是校验、Ossie 是交换时带着的表达式、Fabric 是给 Agent 读的文字，执行者各不相同。

Ossie 正在把这些实现接到同一种格式上。[ossie-converters](https://github.com/apache/ossie-converters) 仓库里已经有 dbt、Cube、Snowflake、Databricks、Tableau、Microsoft、NVIDIA、Palantir、LinkML、OWL、RDFS、SHACL 等几十个目录。看几个转换器的说明，能看出各层之间的转换并不对称：

- **dbt MetricFlow、Cube、NVIDIA Auto Ontology 是双向的**。NVIDIA Auto Ontology 自己就用这个转换器做 Ossie 导入导出，往返一圈 ID、SQL 和原生元数据都保留（2026-12-28 更正：这一点只对 NVIDIA 成立；Cube 把无对应字段的原生特性存进扩展字段，dbt 不承诺无损）；
- **Power BI / Fabric 语义模型双向转换**，输出可以是 TMSL、TMDL 或 Power BI 项目文件夹，离线运行；
- **Palantir 只有一个方向**：Palantir 本体导出 → Ossie；
- **OWL 双向，但经过 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射**（数据集、连接路径、指标）；
- **SHACL 只从 Ossie 生成**：每个实体类型变成一个节点形状，多重性和 `requires` 变成属性形状上的计数。

![接到 Apache Ossie 上的实现：方向、损失与版本|900](../../asset/ossie-converter-landscape-2026-12-15.svg)

另一个现实问题是**版本**。Ossie 唯一正式发布的是 `0.1.1`（2025-12-11）；当前开发草案是 `0.3.0.dev0`，规范写明没有 0.2.0 正式版，声明 `0.2.0.dev0` 的文档都要改成 `0.3.0.dev0`，而且带了一批不兼容修改——`custom_extensions` 改名 `nonportable_extensions`，表达式里的 `dialects` 改名 `nonportable_dialects`，一份文档只放一个模型。可现在各家停在不同的位置：按 Microsoft 转换器的说明，Snowflake 语义视图返回的是 `0.1.1`；Fabric 语义视图支持的是 `0.2.0.dev0` 子集；OntologyBench 引用的也是 `0.2.0.dev0`，用的还是 `custom_extensions`；Microsoft 转换器已经跟到 `0.3.0.dev0`。**"都支持 Ossie"不等于能直接互换**，接之前要先对版本。

## 什么时候需要哪一层

回到开头的选择：

- 主要问题是**口径不统一**——所有报表要用同一个"成功付款订单数"——先把聚合粒度和统一视图或语义模型做好；
- 出现**多个来源、同一实体多种标识**（`merchant_ref` 和 `order_no` 是不是一回事）、**角色歧义**（下单客户还是付款客户），或者同一套定义要给**多个应用和 Agent 复用**——这时本体和映射才开始有价值；
- 问题是**多跳的实例路径**——这笔钱从哪张订单走到哪张发票——再看图；
- 规则需要**真正执行**，先问清楚由谁执行：推理机、SHACL 校验器、SQL，还是只给 Agent 读。

对单表、单报表引入一个只有 `Order` 和日期的本体，收益通常有限。

## 参考

- Apache Ossie：[项目首页](https://ossie.apache.org/)、[核心规范 0.3.0.dev0](https://github.com/apache/ossie/blob/main/core-spec/spec.md)（版本历史一节）、[本体与映射规范](https://github.com/apache/ossie/blob/main/ontology/ontology.md)（关系、多重性与标识）、[路线图](https://github.com/apache/ossie/blob/main/ROADMAP.md)、[FOAF 导入示例](https://github.com/apache/ossie/blob/main/examples/foaf_owl_import.yaml)、[Apache 孵化记录](https://incubator.apache.org/projects/ossie.html)、[ossie-converters](https://github.com/apache/ossie-converters)
- W3C：[OWL 2 概览](https://www.w3.org/TR/owl2-overview/)、[OWL 2 Keys](https://www.w3.org/TR/owl2-syntax/#Keys)、[多元关系模式](https://www.w3.org/TR/swbp-n-aryRelations/#pattern1)、[OWL 2 Primer](https://www.w3.org/TR/owl2-primer/)、[SHACL](https://www.w3.org/TR/shacl/#MinCountConstraintComponent)、[R2RML](https://www.w3.org/TR/r2rml/)
- Microsoft Learn（以下功能均为预览）：[What is Fabric IQ](https://learn.microsoft.com/en-us/fabric/iq/overview)、[Generate ontology from semantic models](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-generate-from-semantic-models)、[Semantic views](https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-overview)、[Semantic view YAML reference](https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-yaml-reference)、[Ontology (new) item definition](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/ontology-definition)、[Materialize an ontology graph](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-graph)、[Define business rules](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules)
- 开源实现：[dbt MetricFlow](https://github.com/dbt-labs/metricflow)、[Cube](https://github.com/cube-js/cube)、[Malloy](https://github.com/malloydata/malloy)、[Ontop](https://github.com/ontop/ontop)、[RMLMapper](https://github.com/RMLio/rmlmapper-java)、[Apache Jena](https://github.com/apache/jena)、[Oxigraph](https://github.com/oxigraph/oxigraph)、[LinkML](https://github.com/linkml/linkml)
- 示例文件：[examples/ontology-04](examples/ontology-04/)（Ossie 语义模型、本体、映射，OWL 2 Turtle）
- 相关文章：[Ontology 系列 01：本体不只是外键](Ontology系列01：本体不只是外键.md)、[Ontology 系列 02：本体能翻译成多少 SQL](Ontology系列02：本体能翻译成多少SQL.md)、[Ontology 系列 03：Fabric IQ 新版本体做什么、不做什么](Ontology系列03：Fabric-IQ新版本体做什么、不做什么.md)、[论文阅读：LLM 能把本体建到哪一步](../../paper/2026-12-14-LLM能把本体建到哪一步.md)、[论文阅读：OA-RAG](../../paper/2026-12-14-OA-RAG.md)
