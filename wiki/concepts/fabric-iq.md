---
title: "Fabric IQ"
created: "2026-12-06"
updated: "2026-12-06"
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
---

# Fabric IQ（Fabric IQ 本体）

## 摘要

Fabric IQ 是 Microsoft Fabric 里的本体（ontology）产品，是 [[enterprise-ontology]] 在数据平台上的一个实例：它把实体类型、关系、规则和指标集中定义一次，绑定到 lakehouse、eventhouse 和语义模型里的数据上，数据留在原系统，本体自己不是查询引擎。当前是新版体验（preview，新建的本体默认就是新版）。

新版的分工是：本体存定义与绑定，ontology agent 按实体绑在哪里选 SQL、KQL、DAX 或 GQL 生成查询并把查询亮出来；图执行是可选的、按需物化；改本体先出提案再写入。它不执行自然语言规则、不校验数据约束、暂不支持按父类做多态查询，也不提供覆盖测试，这些要在 PoC 里单独设计（见 [[ontology-coverage-testing]]）。2026-03 两篇旧版文章的 Claim 留在 [[enterprise-ontology]]，已按新版修订或加限定。

## Claims

### Claim: Fabric IQ 是数据不动的虚拟层，查询由 Agent 生成——ontology agent 按绑定选引擎（eventhouse 用 KQL、lakehouse 用 SQL、语义模型用 DAX、有物化图时关系遍历用 GQL），展示实际执行的查询，但它是模型在生成查询，不是确定性的编译器

- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：Use the ontology agent 文档 https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent ：按绑定选 KQL / SQL / DAX / GQL，"KQL, SQL, and GQL return up to 1,000 rows by default; DAX returns up to 200"，"it never invents data"

> 本体文档原话："it isn't itself a general-purpose data-query engine"，数据"remains in the system that owns it"。agent 每次都展示查询、结果有上限、查不到就直说；Responsible AI FAQ 写明回答"might not always be correct or complete"，草稿、补丁和查询结果都要使用方自己审核——透明是它主要提供的保障。除内置 agent 外，Fabric data agent、operations agent、Foundry IQ、Copilot Studio 都能把本体当数据源，本体还能以 MCP server 开放给自建 agent，读的是同一份定义。对照 Palantir：Funnel 把数据索引进自己的对象数据库，查询和 Action 回写都走自己的引擎，多一份数据要同步，但查询正确性不依赖"翻译"这一步。

### Claim: 新版业务规则只存不执行——规则用自然语言写，ontology 不拿它跑数据也不执行动作，MCP 的 list_ontology_rules 只读；旧版的 Activator 集成新版没有，硬规则要在本体之外写成确定性检查

- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：Define business rules 文档 https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules ："A business rule is a natural-language definition. Ontology doesn't run the rule against data or execute actions"；"The new ontology experience doesn't currently provide direct integration with Activator"，迁移时要在本体之外另配 Activator

> 规则格式是"什么必须成立 / 不能成立 / 通常应当成立"，可挂到实体、属性和关系上（文档例子是冷链：冷柜温度高于商品最高储存温度超过 20 分钟即冷链异常）。想让规则动起来，现成选项是 Fabric operations agent，但规则仍由模型理解。"温度超标必须告警"这类硬规则要在数据管道或告警服务里落成确定性检查，自然语言规则只作软性指引。

### Claim: 继承能建模但不能多态查询——查父类型不会自动返回派生类型的实例，经 MCP 查询也一样；层级多的本体要专门设计"按父类提问"的测试题

- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：ontology agent 文档 Current limitations："Polymorphic queries aren't supported. Querying a parent entity type doesn't automatically return instances of derived entity types. This limitation also applies through MCP."

> 问"设备"不会自动带上"变压器"。理论上查父类可以把各子类的表 UNION 起来（OBDA 的做法），Fabric IQ 目前没有这么做。

### Claim: 图执行是可选层、按需物化——每个本体都能生成一个只有 schema 的图结构，物化是按映射把 delta 表的行写成节点和边；要求实体设主键、只收 lakehouse 或镜像库的 delta 表，绑定语义模型、无绑定或多底表的实体进不了图，源数据变了要手动或定时刷新

- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：Materialize an ontology graph 文档 https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-graph ："ontology defines meaning and graph executes relationships"，"Fabric doesn't materialize it without your input"；Limitations 列出 entity type key required、only delta tables from lakehouses or mirrored databases、semantic model 绑定不支持、无绑定与多底表不可投影；物化"several minutes to several hours"；agent "uses graph only when it materially improves answer quality and explainability"

> 物化和数据库的物化视图是同一个思路：图结构起初像一个只有定义、没有数据的视图，物化之后 GQL 才有执行对象；要主键节点才有身份，要能从一张 delta 表读出来才谈得上搬，源数据变了图不会自己跟着变。适合依赖分析、多跳遍历、最短路径、供应链影响评估。另两个会影响 PoC 的已知问题：Fabric data agent 目前用不了绑定语义模型的本体；关系名重复会让自然语言查询出错（据文章，本次未逐条核对 troubleshooting 页）。这一条取代 [[enterprise-ontology]] 里 2026-08 写的"创建 Ontology 时 Graph 作为子项目自动生成"（旧版描述）。

### Claim: 改本体先出提案再写入——默认 Plan 模式只发现、起草、校验、查询和预览，切到 Act 才写；补丁保留稳定 ID，命名版本可整体恢复，但不能单独撤销 agent 的某一步

- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：ontology agent 文档："Patches preserve stable identifiers (IDs), so downstream queries and integrations keep working"；"There's no per-operation undo… Restoring a version replaces the ontology definition rather than undoing an individual agent operation"

> 从零建本体时 agent 浏览工作区、每张表抽样几行，起草实体、关系和绑定，跑结构和数据依据检查再给预览。发布后它可能提示"Test the ontology"，自己出一批代表性问题用查询回答——能当冒烟测试，但题目是模型出的、没有标准答案可比对，算不上覆盖测试。这是新版里做得最完整的一块，对应 [[enterprise-ontology]] "关系定义像代码一样评审、有版本"的要求。

### Claim: Fabric IQ 解决的是统一语义与过程透明，不是正确性保证——规则执行、数据约束校验、多态查询、覆盖测试四块要在 PoC 里自己补，不能默认平台已兜住

- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> 按 [[ontology-coverage-testing]] 的六项做法逐项对照：覆盖清单要自己做，尤其标出继承、语义模型绑定、多底表这些会掉队的元素；绑定覆盖检查（孤儿、基数）平台只校验定义和能否进图，其余全靠自己；按关系路径的测试题平台只有 agent 自出题自测；硬规则检查全部自己做（Activator 或数据管道）；生成的查询每次都展示，但能否导出统计文档没写；多跳两条路对照平台有物化图和 GQL，对照测试要自己做。以上功能目前都是 preview，旧版体验据文章 2027-01-31 退役（本次未找到原文出处）。

## 冲突与演进

- 2026-12-06：/extract-knowledge 建页（Ontology 系列 02、03）。Fabric IQ 原是 [[enterprise-ontology]] 的 alias；新版文档与 2026-03 旧版文章多处对不上（规则接 Activator、Graph 自动生成），且 5 篇文章围绕它展开，按 2b 作为 enterprise-ontology 的实例单独建页，alias 从 enterprise-ontology 移到本页。旧版 Claim 留在原页，已修订"Graph 自动生成"一条并给"可推理、可行动"一条加新版限定。

## 关联概念

- [[enterprise-ontology]] — `implements` 企业本体在数据平台上的实例：数据不动的虚拟语义层
- [[ontology-coverage-testing]] — `contrasts` 平台兜住了统一语义与透明，覆盖测试的六项做法里大半要自己补
- [[graphrag]] — `contrasts` 本体这一侧有栏目没内容；GraphRAG 的抽取若要受约束，栏目从这里来
- [[rag-architecture-comparison]] — `part-of` "Fabric IQ 定义含义、Foundry IQ 检索合成"的企业 RAG 架构里定义含义的那一半

## 来源日记

- [[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]] — 新版边界：agent 选引擎、规则只存不执行、多态查询与物化限制、Plan / Act、哪些要自己补
- [[Ontology系列02：本体能翻译成多少SQL]] — 虚拟层 vs Palantir 对象存储、DAX 指标与语义模型
- [[Microsoft-Fabric-IQ与本体论]] — 2026-03 旧版体验（开头已加"旧版"说明）
- [[Fabric-IQ本体管理实操]] — 2026-03 旧版实操（开头已加"旧版"说明）
- [[2026-12-03-周四]] — Ontology 系列 01~03 成文
