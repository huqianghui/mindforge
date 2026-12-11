---
title: Ontology 系列 02：本体能翻译成多少 SQL
description: Fabric IQ 的本体自己不是查询引擎，那它的关系和规则能不能全部翻译成 SQL？不能。W3C 为"在关系数据库上查本体"专门划出 OWL 2 QL 子集，代价是去掉传递关系、函数性关系、关系链和同一实体声明。实体、属性、固定步数的关系可以确定性地翻译；传递和多跳要靠递归 SQL 或图引擎；约束能校验不能推理；自然语言规则交给模型，只能测不能证明。Fabric IQ 是数据不动的虚拟层，Palantir 则把数据索引进自己的对象存储。覆盖程度要靠覆盖清单、绑定检查和按关系路径设计的测试题来确认。
created: 2026-12-03
tags:
  - ontology
  - owl
  - obda
  - fabric-iq
  - palantir
  - sql
  - knowledge-graph
---

# Ontology 系列 02：本体能翻译成多少 SQL

[上一篇](Ontology系列01：本体不只是外键.md)的结论是：本体是一层和存储解耦的语义层，数据留在原来的表里。Fabric IQ 的文档说得更直接，本体存放的是定义和绑定，"it isn't itself a general-purpose data-query engine"。

这就引出一个很实际的问题：**本体没有自己的引擎，那它里面的关系和规则，能不能全部翻译成 SQL？怎么确定 SQL 覆盖了所有分支？**

## 规范早就划好了边界

这个问题，W3C 在 OWL 2 的规范里其实已经回答过了。OWL 是语义网里用来写本体的标准语言，它专门定义了一个子集叫 **OWL 2 QL**，设计目标就是让存在关系数据库里的数据"can be queried through an ontology via a simple rewriting mechanism, i.e., by rewriting the query into an SQL query"，而且不用改动数据。

OWL（Web Ontology Language）是 W3C 的推荐标准，基础是描述逻辑。一份 OWL 本体由一组公理组成：有哪些类、类之间谁是谁的子类、有哪些关系、关系两端必须是什么类、某个关系最多几个值。它的语义是模型论的：本体本身不是一张数据清单，而是一组约束，**所有满足这组约束的"世界"都算它的模型**，推理机推出的结论，是在每个模型里都成立的那些事。从这个意义上说，把它理解成"划定了一个解空间"是对的。另外它默认开放世界：没写的事情算"未知"，不算"不成立"，这一点和数据库"查不到就是没有"正好相反。

缩写是 OWL 而不是 WOL，有据可查。2001 年底工作组内部本来已经大体定了叫 WOL，也有人在用 SWOL。Tim Finin 在邮件列表里提议换成 OWL，信里写的全称是"Ontology Web Language"，按这个词序缩写正好是 OWL。他列了四条理由：只有一种读法，好听；好做 logo；猫头鹰象征智慧；还有一段背景故事：MIT 的 Bill Martin 在 1970 年代做过一个知识表示项目也叫 OWL（One World Language），想用一套概念体系表达几乎任何自然语言的意思，可以说是最早想给计算机一门表达意义的通用语言的尝试。常听到的"借《小熊维尼》里那只把自己名字拼成 WOL 的猫头鹰"，原始邮件里没有提，是后来附会的。记起来也简单：猫头鹰代表智慧，本体是让机器"懂"知识。

名字里没有 Description，中文也就不该译成"本体描述语言"。这不只是字面问题，牵涉到语言和本体是什么关系。W3C 的 OWL 概述开头说得很清楚："OWL can be used to explicitly represent the meaning of terms in vocabularies and the relationships between those terms. This representation of terms and their interrelationships is called an ontology." 用 OWL 把术语的含义和术语之间的关系表示出来，**表示出来的这份东西才叫本体**。所以 OWL 是用来定义、表达本体的语言，本体是用它写出来的产物，就像 SQL 的 DDL 和它建出来的数据库 schema、Java 和用它写的程序。本体本身已经是对一个领域的描述，再把 OWL 叫作"描述本体的语言"，像是在描述一个已经存在的本体，把语言和产物的层次弄反了。

"描述"这个词在语义网技术栈里也早有固定所指：RDF 是 Resource Description Framework，资源描述框架；OWL 的形式基础是描述逻辑（Description Logic）。OWL 再译成"描述语言"，同一个词就在三个层次上各指一样东西，读的人很难分清。W3C 收录的几份中文译本用的都是"OWL Web 本体语言"，和正式名称 Web Ontology Language 对得上，我在这个系列里也统一这么叫。

为了保证"一定能改写成 SQL"，这个子集**主动去掉了几样能力**：

- **传递关系**：螺栓组成泵、泵组成机组，推出螺栓属于机组；
- **函数性关系**：一台设备最多安装于一个站点，这种"最多一个"；
- **关系链**：设备安装于站点、站点属于区域，推出设备位于区域，这类由几条**不同的**关系首尾相接、组合出一条新关系；
- **同一实体声明**："系统 A 的 C001 就是系统 B 的 K-77"。规范的解释是，加上它，查询就"no longer first order rewritable"，不能直接用关系数据库技术来实现。

传递关系和关系链容易混。传递关系是**同一条关系**接自己：组成 ∘ 组成 ⊑ 组成，接多少次结果都还是"组成"，所以步数不固定。关系链是**几条不同的关系**按固定顺序接起来，结果是另一条关系：安装于 ∘ 属于 ⊑ 位于。传递其实是关系链的特例（链里每一节都是同一条关系，结果也是它自己）。两者在 OWL 2 QL 里都被去掉，但难处不同：固定长度的链本身只是几次 JOIN，麻烦在它可以和别的公理叠加、递归展开；传递则从一开始就要求不定步数，单条非递归 SQL 写不出来。

所以答案在规范层面就很清楚：**本体能表达的东西，比单条 SQL 能表达的多**。规范是刻意砍掉这些能力，才换来"一定能翻译成 SQL"。

![本体里的东西各自走哪条路执行|900](../../asset/ontology-sql-boundary-2026-12-03.svg)

## 执行的几条路

把本体里的东西按执行方式分开，大致是这样：

**1. 翻译成源系统的查询。** 实体、属性、固定步数的关系，可以确定性地翻译成 JOIN。按本体提问"华东变电站里去年出过故障的设备"，引擎沿着"变电站 → 设备 → 故障"的映射拼出 SQL，交给原来的数据库去跑。学术上这条路线叫基于本体的数据访问（ontology-based data access，OBDA），开源的 Ontop 就是把 SPARQL 查询改写成 SQL。子类在理论上也能翻译：查父类时把各子类的表 UNION 起来。但 Fabric IQ 目前没有这么做，[下一篇](Ontology系列03：Fabric-IQ新版本体做什么、不做什么.md)会讲。

**2. 递归 SQL 或图引擎。** 传递关系、步数不固定的路径，比如"这个部件出故障会影响到哪些下游机组"，用 SQL 只能写 `WITH RECURSIVE`，不是所有引擎都支持，数据一大就慢。Fabric IQ 把这类问题交给可选的图执行层：文档说它适合"multihop traversal, dependency analysis, reachability, or shortest-path questions"，普通查找和聚合继续走源系统。

**3. 校验查询。** 约束（最多一个、两端必须是什么类）可以写成 SQL 找出违规的数据，但不能像推理机那样据此推出新结论。标准语义网路线里用 SHACL 来写这类校验。

**4. 事先做掉。** "同一实体"这件事不在查询时处理，而是交给主数据管理和实体解析提前统一 ID，这是[上一篇](Ontology系列01：本体不只是外键.md)说的"本体的前提"。

**5. 交给模型。** Fabric IQ 的业务规则是用自然语言写的。文档原话是"A business rule is a natural-language definition. Ontology doesn't run the rule against data or execute actions"，规则由读到它的 Agent 在推理时参考。它根本不会被翻译成 SQL，执行得对不对，取决于模型。

还有一处容易漏的：Fabric IQ 里的指标（metric）来自 Power BI 语义模型的 DAX 度量值，由语义模型计算，也不是 SQL。

这里的几个词值得拆开。**语义模型**在微软的语境里指 Power BI / Fabric 里的一类项目：几张事实表、维度表，表之间的关系，再加上一组计算，专门为报表和分析服务。它 2023 年 11 月以前叫数据集（dataset），改名只是换了叫法，对象本身没变；底层是 Analysis Services 的表格模型。它诞生于 Power BI，但不只给 Power BI 报表用：Excel、XMLA 上的工具（SSMS、Tabular Editor、DAX Studio）、Fabric notebook、data agent 和这里说的本体都能读它。离开微软的语境，"语义模型""语义层"是一个更宽的概念，指在原始数据和使用方之间按业务含义定义指标、维度和关系的那一层，dbt Semantic Layer、Cube、Looker 的 LookML 做的都是这类事。**DAX**（Data Analysis Expressions）是写这些计算的公式语言，2009 年随 PowerPivot 推出，由 Analysis Services 团队开发，部分是从更早的 MDX（MultiDimensional Expressions，查多维立方体用的语言）演化来的。为什么缩写成 DAX 而不是 DAE，我没找到微软的正式说法，下面是推测：早期材料常写成 Data Analysis eXpressions，X 代表 Expressions，和 MDX 的 X 是同一个习惯；Expressions 开头读作 "ex"，用 X 表示也顺；DAX 一个音节好念，DAE 不好念。所以可以把 DAX 当成 MDX 的下一代来记，两个名字里的 X 都是 eXpressions。**度量值**（measure）是用 DAX 写的一条计算公式，比如"销售额 = SUM(订单[金额])"、"故障率 = 故障次数 / 运行设备数"。它不存数据，也不属于某一行，而是在查询时按当前的筛选条件（哪个区域、哪个月）现算出一个聚合值。所以度量值不是实体的属性：属性是某台设备自己的值（额定功率），度量值是对一批设备算出来的统计口径（华东区上月故障率）。

语义模型和本体的区别也在这里。语义模型回答"怎么算"：维度怎么切、指标怎么聚合；本体回答"是什么"：有哪些业务对象、它们之间什么关系、有什么规则。两者有重叠（都有表、都有关系），Fabric IQ 也支持从语义模型直接生成本体，但本体并不重新实现 DAX：文档说"the source semantic model remains the owner of the DAX expression"，本体只记下这个指标挂在哪个实体上、业务含义是什么，好让 Agent 用组织已经定好的口径，而不是自己再算一遍。

按这个分法，把一个知识库也建成本体是行得通的。以我自己的个人知识库为例：概念、文章、论断（Claim）是实体，"文章引用概念""概念属于领域"是关系，这些放在 lakehouse 的表里绑定；"某段时间新增的文章数""每个领域的概念数"是度量值，放在语义模型里写成 DAX，挂到本体上成为指标。这样同一个入口既能问"哪些概念同时被这两篇文章引用"，也能问"上个季度新增了多少概念"。要注意[下一篇](Ontology系列03：Fabric-IQ新版本体做什么、不做什么.md)会讲到的限制：实体最好绑在 lakehouse 的 delta 表上，绑定在语义模型上的实体进不了物化图；简单的计数其实不一定要做成度量值，agent 对 lakehouse 生成一条聚合 SQL 也能回答，做成度量值的意义在于口径固定、每次算法一样。

## 两家产品，两条路线

"本体翻译成源系统查询"这个说法，只对 Fabric IQ 成立，Palantir 走的是另一条路。

**Fabric IQ 是虚拟层，数据不动。** 文档写着"Source data remains in the system that owns it, and consuming experiences can query the live bound source rather than copying all data into the ontology"。真正生成查询的是 Agent：ontology agent 按实体绑定的数据源选择查询语言，绑定 eventhouse 用 KQL，绑定 lakehouse 用 SQL，语义模型用 DAX，有物化图时关系遍历用 GQL。它会把实际执行的查询亮出来，查不到数据时直接说没有。但这是模型在生成查询，不是确定性的编译器。

**Palantir 把数据索引进自己的对象存储。** 它有一个叫 Funnel 的服务，从数据集、流数据源读数据，"indexes these data into object databases"，并随源数据更新保持同步。查询走的是这些对象数据库和它的 Object Set Service，不是翻译成 SQL 打回源表。用户通过 Action 修改对象，改动也写在这一层。

两条路各有代价：虚拟层省掉了数据复制，但每次查询的正确性取决于"翻译"这一步；索引进对象存储多了一份数据要同步，但查询和回写都在自己可控的引擎里。

## 怎么确认覆盖到了

先接受一个事实：**模型生成查询这部分，无法证明覆盖了所有分支**，只能测出来、管起来。能做的是把确定性的部分做严，把不确定的部分测清楚。

**先列一张覆盖清单。** 把本体里每个元素（实体类型、属性、关系、继承、规则、指标）列出来，逐个标上执行方式：确定性查询、递归或图、校验、事先处理、交给模型、不支持。标不出来的就是缺口。这一步把"能不能全覆盖"这个模糊问题，变成一张能逐项核对的表。

**检查绑定有没有覆盖到数据。** 每个关系写一条检查 SQL：外键指向不存在实体的比例，有多少实体一条关系都没有，声明为一对一的关系实际有没有一对多（Palantir 文档也说明，一对一的基数只是声明意图，并不强制），父类实例数是否等于各子类之和。这些都是确定性的，可以每天跑。

**按关系路径设计测试题。** 参照代码测试里的分支覆盖：每个关系至少出现在一道题里；每种路径模式（两跳、三跳、经过继承、经过多对多）至少一道；每条规则各准备会触发和不该触发的题。标准答案由人手写 SQL 算出来，由专家确认。跑完统计哪些关系、哪些路径从来没被测到，这就是这个场景下的"分支覆盖率"。

**关键的硬规则另外写成确定性检查。** "超过额定温度必须告警"这类规则，除了写进本体，还要在数据管道或告警服务里落成确定性的检查，不只靠模型去理解。自然语言规则留给软性的指引。

**记录线上实际生成的查询。** 统计用到了哪些表和关系。本体里有、却从来没被用到的关系，要么是没人问，要么是模型不会用，两种情况都值得看一眼。

**多跳问题两条路互相对照。** 同一个多跳问题，用递归 SQL 和图执行各算一遍，结果不一致，就说明某一边漏了分支。

总结成一句话：本体里的实体、关系、约束检查可以确定性地翻译，能做到全覆盖；传递和多跳要靠递归或图；自然语言规则交给模型，只能用测试集和线上记录来衡量。这对 PoC 很关键：只看平均准确率，可能只是题目没有走到难的分支。

## 参考

- [OWL 2 Web Ontology Language Profiles (Second Edition)](https://www.w3.org/TR/owl2-profiles/)（W3C，第 3 节 OWL 2 QL）
- [OWL Web Ontology Language Overview](https://www.w3.org/TR/owl-features/)（W3C，2004，第 1 节）、[OWL2 Web本体语言文档概述 中译文](https://www.lib.szu.edu.cn/nkos/OWL2/OWL2OverviewSimplifiedChinese.htm)（深圳大学图书馆 NKOS 研究室，经 W3C Translations 发布）
- [Re: NAME: SWOL versus WOL](https://lists.w3.org/Archives/Public/www-webont-wg/2001Dec/0169.html)（Tim Finin，W3C WebOnt 工作组邮件列表，2001-12-27）、[Data Analysis Expressions](https://en.wikipedia.org/wiki/Data_Analysis_Expressions)（Wikipedia）
- [What is ontology (preview)?](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)、[Define business rules](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules)、[Use the ontology agent](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent)（Microsoft Fabric 文档）
- [Object backend overview](https://www.palantir.com/docs/foundry/object-backend/overview)、[Create a link type](https://www.palantir.com/docs/foundry/object-link-types/create-link-type)（Palantir Foundry 文档）
- 相关文章：[Graph Engineering 的三重含义](../AI/Graph-Engineering/Graph-Engineering的三重含义.md)、[Palantir Ontology 的工程实践](../../product/Palantir-Ontology的工程实践.md)
