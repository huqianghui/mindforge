---
title: Ontology 系列 03：Fabric IQ 新版本体做什么、不做什么
description: 对照 Fabric IQ 新版本体（preview）的文档看它的边界。它做到的：ontology agent 按实体绑定的数据源选 KQL、SQL、DAX 或 GQL 并展示查询，图执行可选、按需物化，改本体先出提案、补丁保留稳定 ID、命名版本可回滚。它不做的：自然语言规则只存不执行，新版去掉了 Activator 集成；查父类不返回子类实例；物化图要求主键且只收 delta 表；没有数据约束校验和覆盖测试。这些缺口要在 PoC 里单独设计。
created: 2026-12-03
tags:
  - ontology
  - fabric-iq
  - microsoft-fabric
  - ai-agent
  - graph
---

# Ontology 系列 03：Fabric IQ 新版本体做什么、不做什么

我在今年 3 月写过两篇 Fabric IQ 的文章：[Microsoft Fabric IQ 与本体论](../../Azure/fabricIQ/Microsoft-Fabric-IQ与本体论.md)和 [Fabric IQ 本体管理实操](../../Azure/fabricIQ/Fabric-IQ本体管理实操.md)。现在回头看文档，本体已经换成了新版体验：新建的本体默认就是新版，旧版 2027 年 1 月 31 日退役。规则、图、Agent 这几块的做法都变了，那两篇的部分描述已经对不上了。

[上一篇](Ontology系列02：本体能翻译成多少SQL.md)讲了本体能翻译成多少 SQL，以及覆盖程度该怎么测。这篇把新版的文档逐页对照一遍，看哪些事平台已经兜住了，哪些要自己补。以下说的功能目前都还是 preview。

![Fabric IQ 中一个问题被回答的路径|900](../../asset/fabric-iq-agent-routing-2026-12-03.svg)

## 查询由 Agent 生成，按绑定选引擎

本体自己不执行查询。文档的说法是，本体存放和提供定义与绑定，Agent 和看板拿它当上下文，"execute against the appropriate bound data sources"。

内置的 ontology agent 按实体绑定在哪里选查询语言：绑定 eventhouse 的用 KQL，绑定 lakehouse 的用 SQL，语义模型里的表、列、度量值用 DAX，本体有物化图时，关系遍历用 GQL。它每次都把实际执行的查询亮出来，结果有上限（KQL、SQL、GQL 默认最多 1,000 行，DAX 最多 200 行）；查不到数据时直接说，文档原话是"it never invents data"。

这几种数据源各是什么，顺带说清楚。**Eventhouse** 是 Fabric 实时智能（Real-Time Intelligence）里的存储和计算引擎，底下是一个或多个 KQL 数据库，用的就是 Azure Data Explorer（Kusto）那套引擎。它是列式存储，按摄入时间分区、默认给每列建索引，专门为日志、遥测、IoT 这类按时间追加的数据优化。所以"时序数据库还是列式数据库"不必二选一：存储格式是列式的，主要场景是时序和事件数据。**GQL** 不是 GraphQL。GraphQL 是给 Web API 用的接口查询语言，和图数据库没有关系；GQL（Graph Query Language）是 2024 年发布的 ISO/IEC 39075 国际标准，由制定 SQL 的同一个 ISO 工作组制定，写法接近 Neo4j 的 Cypher，用 `MATCH` 描述节点和边的模式。Fabric 的图（Graph in Microsoft Fabric）支持的就是它。

透明是它主要提供的保障。至于查询对不对，Responsible AI FAQ 写得很清楚：回答"might not always be correct or complete"，草稿、补丁和查询结果都要使用方自己审核。

除了内置 agent，Fabric data agent、Fabric operations agent、Foundry IQ、Copilot Studio 都能把本体当作数据源；本体还能以 MCP server 的形式开放给自建的 Agent。这几种读的是同一份定义，这正是本体想解决的"大家各自理解一遍"的问题。

## 规则只存不执行

新版的业务规则用自然语言写，格式是"什么必须成立、什么不能成立、什么通常应当成立"，可以挂到实体、属性和关系上。文档举的例子是冷链：冷冻商品所在冷柜的温度高于商品最高储存温度超过 20 分钟，就算冷链异常。

但文档也写明了它的边界："A business rule is a natural-language definition. Ontology doesn't run the rule against data or execute actions." 通过 MCP 的 `list_ontology_rules` 可以把规则读出来，这个工具是只读的，"leaving it up to you to interpret and operationalize the rules because ontology doesn't execute on them"。

旧版本体可以把规则接到 Activator 上做告警，**新版去掉了这个集成**，要在本体之外另配 Activator。想让规则真正"动起来"，现成的选项是 Fabric operations agent：用自然语言配置指令和规则，持续监控数据，条件满足时发 Teams 通知或执行配好的动作。但规则本身仍然是交给模型去理解的。

所以，像"温度超标必须告警"这样的硬规则，还是要在本体之外写成确定性的检查。

## 继承能建模，暂时不能多态查询

新版支持实体继承：定义一个通用的实体类型，再派生出更具体的类型，派生类型继承父类的属性。但 ontology agent 的限制里写着："Polymorphic queries aren't supported. Querying a parent entity type doesn't automatically return instances of derived entity types." 通过 MCP 查询也一样，故障排查页把它列为已知问题。

意思是：**问"设备"，不会自动带上"变压器"**。客户的本体如果层级多，这一点影响很大，测试题里要专门设计"按父类提问"的题目。

## 图执行可选，按需物化

新版把图定位成一个可选的执行层。文档的说法是"ontology defines meaning and graph executes relationships"：每个本体都可以生成一个图结构，但默认不加载实例数据，需要时才选择要物化的实体和关系。它适合依赖分析、多跳遍历、最短路径、供应链影响评估这类问题；agent 只在"materially improves answer quality and explainability"时才走图。

这里的"物化"和数据库里的物化视图是同一个思路，只是产物不同。物化视图是把一条 SQL 的结果事先算好、存成一张表，查询时直接读结果，不再现算。本体生成的图结构起初只有 schema：哪些实体是节点、哪些关系是边、它们各自绑到哪张表，像一个只有定义、没有数据的视图。物化就是按这份映射，把 delta 表里的行真的读出来，写成图引擎里的节点和边。物化之前，数据还是一行行躺在 lakehouse 的表里，图引擎手里没有东西可遍历；物化之后，数据以图的形式存在 Fabric 的图里，GQL 才有了执行对象。这也解释了下面几条限制：要有主键，节点才有身份；要能从一张 delta 表读出来，才谈得上搬；源数据变了，图不会自己跟着变，要刷新，和物化视图要刷新是一回事。

物化有几条硬限制：

- 实体必须设了主键才能进图；
- 只支持 lakehouse 或镜像数据库里的 delta 表，**绑定在语义模型上的实体进不了图**；
- 没有绑定数据的实体或关系、有多张底表的实体或关系，都不能进图；
- 物化要几分钟到几小时，源数据更新后要手动刷新，或者设定时刷新。

另外两个已知问题也会影响 PoC：Fabric data agent 目前用不了绑定语义模型的本体；关系名重复会导致自然语言查询出错，关系名必须唯一。

## 改本体：先出提案，再写入

这一块是新版做得最完整的。ontology agent 有两种模式：默认的 **Plan 模式**只做发现、起草、校验、查询和预览，不改任何东西；切到 **Act 模式**才会写入。

从零建本体时，它会先浏览工作区、抽样每张表的几行数据，起草实体、关系和绑定，跑结构和数据依据的检查，再给出预览。修改已有本体时，它提出一个补丁，把改动的和不变的并排显示，并且**保留稳定 ID**，下游的查询和集成不会因此失效。命名版本可以回滚到任意保存点，但不能单独撤销 agent 的某一步。

发布以后，agent 可能会提示 "Test the ontology"：它自己生成一批有代表性的问题，用查询去回答。这能当冒烟测试用，但题目是模型出的，也没有标准答案可比对，算不上覆盖测试。

## 哪些要自己补

把[上一篇](Ontology系列02：本体能翻译成多少SQL.md)列的几项做法对照下来：

| 做法             | Fabric IQ 提供了什么 | 仍需自己做                           |
| -------------- | --------------- | ------------------------------- |
| 覆盖清单（每个元素怎么执行） | agent 按绑定选引擎    | 清单本身，尤其要标出继承、语义模型绑定、多底表这些会掉队的元素 |
| 绑定覆盖检查（孤儿、基数）  | 只校验定义和能不能进图     | 全部                              |
| 按关系路径设计测试题     | agent 自己出题自测    | 专家写的标准答案、路径覆盖统计                 |
| 硬规则写成确定性检查     | 规则只存不执行         | 全部，可以放在 Activator 或数据管道里        |
| 记录生成的查询        | 每次都展示查询         | 收集和统计（文档没写能不能导出，需要确认）           |
| 多跳问题两条路对照      | 有物化图和 GQL       | 对照测试                            |

一句话概括：Fabric IQ 把业务定义集中了起来，由 agent 按数据源选 SQL、KQL、DAX 或 GQL，并把查询过程亮给人看，解决的是统一语义和过程透明。它不执行规则，不校验数据约束，暂时不支持按父类做多态查询，也不提供覆盖测试。这几块要在 PoC 里单独设计，不能默认平台已经兜住了。

## 参考

- [What is ontology (preview)?](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)、[Use the ontology agent](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent)、[Agent integration options](https://learn.microsoft.com/en-us/fabric/iq/ontology/concepts-agent-integration)
- [Define business rules](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules)、[Materialize an ontology graph](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-graph)、[Bind data](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-bind-data)
- [Troubleshoot ontology](https://learn.microsoft.com/en-us/fabric/iq/ontology/resources-troubleshooting)、[Responsible AI FAQ for the ontology agent](https://learn.microsoft.com/en-us/fabric/iq/ontology/resources-responsible-ai-faq)
- 下一篇：[Ontology 系列 04：语义模型、本体、映射和图](Ontology系列04：语义模型、本体、映射和图.md)
