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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[owl-c01]] OWL 的语义是模型论的、默认开放世界——本体是一组约束，所有满足约束的"世界"都是它的模型，推理结论是在每个模型里都成立的事；没写的算"未知"，和数据库"查不到就是没有"的封闭世界相反（可用 · active）
- [[owl-c02]] OWL 是用来定义、表达本体的语言，本体是用它写出来的产物——中文应译"Web 本体语言"，不译"本体描述语言"（可用 · active）
- [[owl-c03]] OWL 2 QL 为保证"一定能改写成 SQL"主动去掉了传递关系、函数性关系、关系链和同一实体声明等能力——本体能表达的比单条 SQL 多，是规范刻意砍掉这些才换来可翻译（可用 · active）
- [[owl-c04]] OWL 本体同时有形式公理和文字注释两部分——在 OWL 直接语义下注释不影响推理结论、推理机直接忽略；所以"推理机能算出来"与"要读定义文字才知道"是两类不同的问题（可用 · active）
- [[owl-c05]] 推理机可以把 A ⊑ ∃r.B 形式的推论预先物化成类级三元组 (A, r, B)、和注释一起存进同一张 RDF 图，再用 SPARQL 的 SELECT / ASK / DESCRIBE 查——查询方只查一条边，拿到的可能是多步推理才得到的结论（可用 · active）
- [[owl-c06]] OWL 2 EL 是大型生物医学本体的常用子集——SNOMED CT 属于 EL，Gene Ontology 除一条逆属性公理外也在 EL 内，FoodOn 用到全称限制、否定、并集和基数限制，属于更强的 SRIQ；用 EL 推理机服务 FoodOn 时，EL 之外的那部分推理是否完整要另外确认（可用 · active）
- [[owl-c07]] `owl:hasKey` 会产生身份推理，和数据库 `UNIQUE` 拒绝写入不同——两个不同的 IRI 只要键值相同，推理机就认为它们是同一个对象；键相同、单值属性取值不同时才不一致。HermiT 四种情况：原样一致；加一条键同金额同的重复分摊仍一致（两个名字被认作同一个分摊）；键同金额一个 80 一个 81 不一致（合并后的对象有两个不同的单值金额）；加一笔没写订单的支付仍一致（已验证 · active）
- [[owl-c08]] 开放世界下公理的存在性不等于数据的完整性——本体声明"每笔支付都关联某个订单"（`someValuesFrom`），数据里缺了这条链接，推理机并不报错，因为这个值可以存在、只是还没写出来；要列出缺填的记录，在 RDF 上用 SHACL 的 `sh:minCount 1`，在源数据上写一条 SQL 校验（已验证 · active）
- [[owl-c09]] OWL 的属性只有二元——"付款、发票、金额"这样的三元关系按 W3C 多元关系模式引入一个中间类（`PaymentAllocation`），用三条属性表达三个角色，再用 `hasKey` 声明复合身份；OWL 2 适合做 O 层（形式语义、一致性检查、推隐含关系），它不管指标口径（仍由 SQL、DAX 或语义模型定义），也不管数据从哪来（关系表到 RDF 的映射另配，如 W3C 的 R2RML）（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[apache-ossie-c01]] Ossie 是交换格式而非逻辑语言——前身 OSI 的核心是在 BI、AI 工具之间交换语义模型，因为光统一模型结构仍不知道两个字段是不是同一业务身份，工作组才加了本体与映射两份文档；支持本体和映射的 PR 于 2026-05-29 合入，项目 2026-06-22 进入 Apache 孵化，是两条不同的时间线（可用 · active）
- [[apache-ossie-c03]] Ossie 的约束建立在函数依赖与逻辑表达式上——`ManyToOne` 表示"至多一个"（每个订单至多一个下单日，多张订单可同一天下单），要求"每个都有"得另加存在性约束 `requires`；三元以上关系表示前 n−1 个角色决定第 n 个；官方验证器会提示 `requires` 和 `derived_by` 里的表达式不做语法检查，这类表达式跨工具怎么执行曾在规范仓库专门讨论（可用 · active）
- [[apache-ossie-c06]] 与 OWL 互转保住的是信息、不是推理——FOAF 导入示例把 `owl:Person` 写成 `EntityType`，用 IRI 连回来源，把 `owl:equivalentClass` 的原文存进 `annotations`（支持注释的 PR 于 2026-11-19 合入）；等价类推理要由能解释这条公理的工具来做，Ossie 文档本身不执行（可用 · active）
- [[enterprise-ontology-c26]] 同一组数据分四问、落在四层上——"报表算几笔"是语义模型（粒度与口径）、"这笔付款对应哪张订单"是本体与映射（身份、角色、关系；哪列识别哪个对象）、"分摊了多少"是 OWL 的三元关系与身份推理、"从订单走到发票"是实例图（明确的边、先物化）；口径不统一先做语义模型，多来源多标识、角色歧义或多应用复用时本体与映射才有价值，多跳路径再看图，规则要执行先问由谁执行（待验证 · active）
- [[enterprise-ontology-c28]] 同叫"约束"，四处执行者各不相同——OWL 公理参与开放世界推理（`hasKey` 合并同键对象、单值属性两个不同值才不一致，缺一条链接不报错）；SHACL 是封闭世界校验（`sh:minCount 1` 列出缺填记录）；Ossie 的 `requires` / `derived_by` 是交换时带着的表达式，由接收方决定怎么执行；Fabric IQ 的业务规则是给 Agent 读的自然语言，平台不执行；数据库 `UNIQUE` 则是写入时拒绝——三家写法不同，是因为 OWL 2 是逻辑语言、Ossie 是交换格式、Fabric IQ 是产品（待验证 · stale）
- [[fabric-iq-c07]] 新版本体的键只能是单值、一张表只能有一种绑定用途——`keyProperty` 只能写一个属性（规范写明 scalar and singular），复合身份要在上游生成稳定键；同一张表不能既是某个实体的 backing table、又是关系的 junction table，否则报 `BackingTableBoundMoreThanOnce`；要在关系上保留属性（如分摊金额），就把中间表做成实体，用两条有向关系连两端（可用 · active）
- [[oa-rag-c07]] OA-RAG 和 Text2SQL 骨架相同（LLM 把自然语言翻成形式查询、交给确定性引擎），差别有二——规则放在哪、由谁执行（数据字典里的规则每次靠模型正确应用，本体公理由推理机统一解释、预先算好）；以及前提从哪来（Text2SQL 假设问题能完全用库的词汇表达，OA-RAG 研究前提分散在公理、注释和模型知识里的混合情况）（可用 · active）

**说明本页关联的 Claim**

- [[apache-ossie]] `contrasts` 本页：[[apache-ossie-c01]]、[[apache-ossie-c03]]、[[apache-ossie-c06]]、[[owl-c09]]
- [[enterprise-ontology]] `uses` 本页：[[enterprise-ontology-c26]]、[[enterprise-ontology-c28]]
- [[fabric-iq]] `contrasts` 本页：[[fabric-iq-c07]]、[[owl-c09]]
- [[oa-rag]] `uses` 本页：[[oa-rag-c07]]
- 本页 `contrasts` [[apache-ossie]]：[[apache-ossie-c01]]、[[apache-ossie-c03]]、[[apache-ossie-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-16：/extract-knowledge 收入 Ontology 系列 04：新增 3 条（`hasKey` 身份推理与 HermiT 四种情况、开放世界下存在性 ≠ 完整性、二元属性与多元关系模式 / OWL 的边界）。新建 [[apache-ossie]] 作对照页。

- 2026-12-15：/extract-knowledge 建页（structural-gaps 第 1 节名词缺口 `owl`，3 篇文章）。从 [[enterprise-ontology]] 移入 3 条（开放世界语义、译名、OWL 2 QL 边界），内容与来源不变，开放世界一条补 OA-RAG 的工程含义；新增 3 条（公理与注释、推论物化成三元组、EL 子集）。"五条执行路线"一条讲的是企业本体落到执行层，仍留在 [[enterprise-ontology]]。

## 关联概念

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

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 owl `part-of` enterprise-ontology｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 39572a5f
