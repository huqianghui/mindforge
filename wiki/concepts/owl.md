---
title: "OWL"
created: "2026-12-15"
updated: "2026-12-16"
tags:
  - wiki
  - concept
  - owl
  - ontology
  - description-logic
  - semantic-web
aliases:
  - "Web 本体语言"
  - "Web Ontology Language"
  - "OWL 2"
  - "描述逻辑"
related:
  - "[[enterprise-ontology]]"
  - "[[oa-rag]]"
  - "[[ontology-learning]]"
  - "[[apache-ossie]]"
---

# OWL（Web 本体语言）

## 摘要

OWL（Web Ontology Language）是 W3C 用来写本体的标准语言，形式基础是描述逻辑（Description Logic）。一份 OWL 本体由两部分组成：**公理**（有哪些类、谁是谁的子类、关系两端是什么类、某关系最多几个值），推理机可以据此严格推出隐含关系；**注释**（名称、同义词、定义、说明），写给人看，推理机不读。它的语义是模型论的、默认开放世界——没写的算"未知"，不算"假"。

OWL 2 按计算代价划出几个子集（profile）：QL 为了"一定能改写成 SQL"砍掉了传递关系等能力，EL 为大型生物医学本体（SNOMED CT、Gene Ontology）设计，推理是多项式时间。工程上常见的用法是让推理机把全部推论先算好、物化成 RDF 三元组，再用 SPARQL 查询——[[oa-rag]] 就是这么接给 Agent 的。OWL 在企业本体里的位置见 [[enterprise-ontology]]。

## Claims

### Claim: OWL 的语义是模型论的、默认开放世界——本体是一组约束，所有满足约束的"世界"都是它的模型，推理结论是在每个模型里都成立的事；没写的算"未知"，和数据库"查不到就是没有"的封闭世界相反
- **ID**：owl-c01
- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]、[[2026-12-14-OA-RAG]]（ASK 返回 Not Entailed 不等于假）
- **首次出现**：2026-12-05
- **最近更新**：2026-12-15
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **漂移复核**：2026-12-13 确认——来源文章 12-11 只补了 OWL 命名与译名两段、把"描述本体的标准语言"改为"写本体的标准语言"，本条内容不受影响

> OWL 是 W3C 推荐标准，基础是描述逻辑，一份本体由公理组成：有哪些类、谁是谁的子类、有哪些关系、两端是什么类、某关系最多几个值。把它理解成"划定了一个解空间"是对的。缩写由来：2001 年底 WebOnt 工作组本已大体定名 WOL，Tim Finin 在邮件列表提议改 OWL（信里写的是"Ontology Web Language"），理由是读法唯一、好做 logo、猫头鹰象征智慧，并提到 Bill Martin 1970 年代的知识表示项目 OWL（One World Language）；"借《小熊维尼》里把名字拼成 WOL 的猫头鹰"在原始邮件里没有，是后来附会的。工程含义：OA-RAG 的 ASK 查询返回 Not Entailed 只表示"推不出"，本体可能不完整，论文专门在提示词里告诉模型这一点。（2026-12-15 由 [[enterprise-ontology]] 移入）

### Claim: OWL 是用来定义、表达本体的语言，本体是用它写出来的产物——中文应译"Web 本体语言"，不译"本体描述语言"
- **ID**：owl-c02
- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]、[[Microsoft-Fabric-IQ与本体论]]（DTDL 是模型定义语言，12-11 同批改正）
- **首次出现**：2026-12-11
- **最近更新**：2026-12-11
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-12-11 确认——依据：W3C OWL Overview 第 1 节 https://www.w3.org/TR/owl-features/ ："OWL can be used to explicitly represent the meaning of terms in vocabularies and the relationships between those terms. This representation of terms and their interrelationships is called an ontology."；经 W3C Translations 发布的中文译本均作"OWL Web 本体语言"（如 https://www.lib.szu.edu.cn/nkos/OWL2/OWL2OverviewSimplifiedChinese.htm ）

> 用 OWL 把术语的含义和关系表示出来，表示出来的那份东西才叫本体：OWL 与本体的关系，相当于 SQL DDL 与它建出来的 schema、Java 与用它写的程序。"本体描述语言"把语言说成在描述一个已存在的本体，层次弄反了；而且"描述"在语义网里已有固定所指——RDF 是资源描述框架（Resource Description Framework），OWL 的形式基础是描述逻辑（Description Logic），再叫"描述语言"会让一个词在三个层次各指一物。英文名本身也不含 Description：正式名称是 Web Ontology Language，缩写 OWL 来自 Finin 的提议（见上一条），不是从用途逐词推出来的。同理，DTDL 是 Digital Twins Definition Language，也是"定义语言"。（2026-12-15 由 [[enterprise-ontology]] 移入）

### Claim: OWL 2 QL 为保证"一定能改写成 SQL"主动去掉了传递关系、函数性关系、关系链和同一实体声明等能力——本体能表达的比单条 SQL 多，是规范刻意砍掉这些才换来可翻译
- **ID**：owl-c03
- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-13
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-12-06 确认——依据：W3C OWL 2 Profiles 第 3 节 https://www.w3.org/TR/owl2-profiles/ ：不支持 TransitiveObjectProperty、Functional / InverseFunctional 属性、property chains、SameIndividual（还有基数限制、HasKey、并集等）；加入同一实体断言会让查询"no longer first order rewritable"；查询可"rewriting the query into an SQL query that is then answered by the RDBMS system"
- **漂移复核**：2026-12-13 确认——来源文章 12-11 只补了 OWL 命名与译名两段、把"描述本体的标准语言"改为"写本体的标准语言"，本条内容不受影响

> 传递关系和关系链容易混：传递是同一条关系接自己（组成 ∘ 组成 ⊑ 组成），步数不固定；关系链是几条不同关系按固定顺序接起来得到另一条关系（安装于 ∘ 属于 ⊑ 位于），传递是链的特例。难处不同——固定长度的链本身只是几次 JOIN，麻烦在它能和别的公理叠加、递归展开；传递从一开始就要求不定步数，单条非递归 SQL 写不出来。（2026-12-15 由 [[enterprise-ontology]] 移入）

### Claim: OWL 本体同时有形式公理和文字注释两部分——在 OWL 直接语义下注释不影响推理结论、推理机直接忽略；所以"推理机能算出来"与"要读定义文字才知道"是两类不同的问题
- **ID**：owl-c04
- **来源**：[[2026-12-14-OA-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-12-14 核对——依据：arXiv 2610.36335v1 §3："Under OWL direct semantics, annotations do not affect DL entailments and are therefore ignored by DL reasoners"；轻量描述逻辑 EL+ 的概念构造为 ⊤、原子概念、合取、存在限制，公理含一般概念包含、等价与角色包含

> 例：Graduate ⊑ Student、Student ⊑ ∃affiliatedWith.Department，可推出 Graduate ⊑ ∃affiliatedWith.Department。注释（rdfs:label、rdfs:comment、定义、同义词、交叉引用）提供词汇与说明，是"非形式但重要"的领域知识。OA-RAG 正是利用这一区分造了两套题：同一批题，把存在限制从公理里删掉、改写成自然语言追加到定义里，信息仍在本体里，但推理机单靠剩下的公理推不出答案。

### Claim: 推理机可以把 A ⊑ ∃r.B 形式的推论预先物化成类级三元组 (A, r, B)、和注释一起存进同一张 RDF 图，再用 SPARQL 的 SELECT / ASK / DESCRIBE 查——查询方只查一条边，拿到的可能是多步推理才得到的结论
- **ID**：owl-c05
- **来源**：[[2026-12-14-OA-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **置信度**：0.8
- **状态**：active
- **证据类型**：实验论文
- **复核**：2026-12-14 核对——依据：arXiv 2610.36335v1 §3 与附录 A："decides ASK and SELECT queries over the entailment closure of the ontology, precomputed with the OWL EL reasoner Whelk and stored in Oxigraph"；数据集用 ELK 与 HermiT 构建和校验

> SELECT 返回变量绑定，ASK 检查模式是否存在，DESCRIBE 返回资源描述。推论物化之后，Agent 不必会写推理规则，也不必等推理机在线运行；代价是本体一改就要重算闭包。和 Text2SQL 的对照见 [[oa-rag]]。

### Claim: OWL 2 EL 是大型生物医学本体的常用子集——SNOMED CT 属于 EL，Gene Ontology 除一条逆属性公理外也在 EL 内，FoodOn 用到全称限制、否定、并集和基数限制，属于更强的 SRIQ；用 EL 推理机服务 FoodOn 时，EL 之外的那部分推理是否完整要另外确认
- **ID**：owl-c06
- **来源**：[[2026-12-14-OA-RAG]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **置信度**：0.7
- **状态**：active
- **证据类型**：实验论文（规模与表达力）+ 判断（完整性一句）
- **复核**：2026-12-14 核对——依据：arXiv 2610.36335v1 附录 C 与表 4（GO 51,986 个命名概念、9 个角色、82,950 条公理；FoodOn 30,995 / 69 / 44,986；SNOMED CT 374,546 / 126 / 375,261）；"FoodOn 部分推理是否完整"论文没有讨论，是笔记的判断

> 不同 profile 的取舍不一样：QL 为了能改写成 SQL 砍掉传递关系，EL 保留存在限制和合取、推理是多项式时间，适合几十万概念的术语体系。选推理机时要先看本体实际用了哪些构造。

### Claim: `owl:hasKey` 会产生身份推理，和数据库 `UNIQUE` 拒绝写入不同——两个不同的 IRI 只要键值相同，推理机就认为它们是同一个对象；键相同、单值属性取值不同时才不一致。HermiT 四种情况：原样一致；加一条键同金额同的重复分摊仍一致（两个名字被认作同一个分摊）；键同金额一个 80 一个 81 不一致（合并后的对象有两个不同的单值金额）；加一笔没写订单的支付仍一致
- **ID**：owl-c07
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验（作者用 HermiT 跑四种情况）+ 规范
- **复核**：2026-12-16 核对——依据：W3C OWL 2 Structural Specification §9.5 Keys https://www.w3.org/TR/owl2-syntax/#Keys ："no two distinct (named) instances of CE can coincide on the values of all object property expressions OPE_i and all data property expressions DPE_j"；键公理只对本体里显式命名的个体生效，这是它与 `InverseFunctionalObjectProperty` 的主要差别

> 例子：`:PaymentAllocation` 声明 `owl:hasKey ( :allocationPayment :allocationInvoice )`，`:allocationAmount` 是 `owl:FunctionalProperty`。`hasKey` 的作用是"认同"而不是"拒绝"：想在写入时阻止重复，仍要靠数据库的 `UNIQUE`；想在 RDF 图上发现同键记录，SHACL 的 `sh:maxCount` 一类校验才是报错的那一边。两套机制各有用途，不能互相替代。

### Claim: 开放世界下公理的存在性不等于数据的完整性——本体声明"每笔支付都关联某个订单"（`someValuesFrom`），数据里缺了这条链接，推理机并不报错，因为这个值可以存在、只是还没写出来；要列出缺填的记录，在 RDF 上用 SHACL 的 `sh:minCount 1`，在源数据上写一条 SQL 校验
- **ID**：owl-c08
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验（HermiT 第四种情况）+ 理论（长效）

> 这是本页第一条"默认开放世界"的工程后果：OA-RAG 那边是 ASK 返回 Not Entailed 不等于假，这边是缺链接不等于不一致。最容易误会的正是这一条——"本体里写了必须有"和"数据里确实有"要分开看。[[fabric-iq]] 的做法是把"每笔支付必须关联一笔订单"写成自然语言规则、平台不执行，缺失外键也要由数据处理或校验流程来查，殊途同归。

### Claim: OWL 的属性只有二元——"付款、发票、金额"这样的三元关系按 W3C 多元关系模式引入一个中间类（`PaymentAllocation`），用三条属性表达三个角色，再用 `hasKey` 声明复合身份；OWL 2 适合做 O 层（形式语义、一致性检查、推隐含关系），它不管指标口径（仍由 SQL、DAX 或语义模型定义），也不管数据从哪来（关系表到 RDF 的映射另配，如 W3C 的 R2RML）
- **ID**：owl-c09
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：规范（W3C 多元关系模式）+ 实例

> 中间类的写法：`:P10-I01 a :PaymentAllocation ; :allocationPayment :P10 ; :allocationInvoice :I01 ; :allocationAmount 80.00`，`rdfs:subClassOf` 两条 `someValuesFrom` 限制要求分摊必须指向一笔支付和一张发票。对照 [[apache-ossie]]：Ossie 的关系可以直接是多元的，前 n−1 个角色决定第 n 个；对照 [[fabric-iq]]：新版本体里要在关系上保留金额，就把分摊表做成实体而不是 junction table。三家为什么写法不同见 [[enterprise-ontology]]。

## 冲突与演进

- 2026-12-16：/extract-knowledge 收入 Ontology 系列 04：新增 3 条（`hasKey` 身份推理与 HermiT 四种情况、开放世界下存在性 ≠ 完整性、二元属性与多元关系模式 / OWL 的边界）。新建 [[apache-ossie]] 作对照页。

- 2026-12-15：/extract-knowledge 建页（structural-gaps 第 1 节名词缺口 `owl`，3 篇文章）。从 [[enterprise-ontology]] 移入 3 条（开放世界语义、译名、OWL 2 QL 边界），内容与来源不变，开放世界一条补 OA-RAG 的工程含义；新增 3 条（公理与注释、推论物化成三元组、EL 子集）。"五条执行路线"一条讲的是企业本体落到执行层，仍留在 [[enterprise-ontology]]。

## 关联概念

- [[enterprise-ontology]] — `part-of` 计算机本体的标准表示语言；企业本体落到执行层的五条路线见该页
- [[apache-ossie]] — `contrasts` OWL 是逻辑语言、开放世界、键与基数参与推理；Ossie 是交换格式、约束是函数依赖与表达式、由接收方执行；经 LinkML 互转会丢推导规则与映射

（[[oa-rag]] 以 `uses` 指向本页：用 Whelk 物化推论、SPARQL 查询；[[ontology-philosophy]] 以 `grounds` 指向本页。）

## 来源日记

- [[Ontology系列02：本体能翻译成多少SQL]] — OWL 语义、缩写由来、OWL 2 QL 边界
- [[Microsoft-Fabric-IQ与本体论]] — OWL / DTDL 译名
- [[本体论：从哲学到计算机科学]] — 计算机本体论与 OWL 的位置
- [[2026-12-14-OA-RAG]] — 公理与注释、描述逻辑 EL、推论物化与 SPARQL、三个本体的表达力
- [[2026-12-14-周一]] — OA-RAG 论文笔记成文
- [[Ontology系列04：语义模型、本体、映射和图]] — `hasKey` 身份推理与 HermiT 四种情况、开放世界下缺链接不报错、多元关系模式、OWL 不管口径与来源
- [[2026-12-15-周二]] — Ontology 系列 04 成文
