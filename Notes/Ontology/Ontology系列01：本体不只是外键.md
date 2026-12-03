---
title: Ontology 系列 01：本体不只是外键
description: 本体里的关系落到存储上，就是外键和关联表，Palantir 与 Fabric IQ 的文档都这么写；差别在于意思写在哪里。第三范式按怎么存来拆表，本体按业务含义组织、再映射回这些表，是一层和存储解耦的语义层。关系的定义由专家维护，关系的实例大多从数据映射、从文档抽取或由规则推出；统一 ID 来自主数据管理，是本体的前提；加一种关系的物理成本差不多，真正的差别是下游能不能共用同一套定义。
created: 2026-12-03
tags:
  - ontology
  - knowledge-graph
  - data-modeling
  - fabric-iq
  - palantir
  - semantic-layer
---

# Ontology 系列 01：本体不只是外键

一次客户交流里，对方讲 GraphRAG 和 PIKE-RAG，图里的节点是实体，边是实体之间的关系。我脑子里马上对上了本体：本体也讲实体、属性和关系。再往下想，又冒出一个更朴素的问题：数据库设计里，第三范式遇到多对多关系，也是单独建一张关联表来存，本体里的"关系"和这张表到底有什么不一样？

这个问题我来回想了好几轮，中间有两处一开始说过头了，后来对照文档才改过来。这篇按改过之后的结论来写。

## 存储上，关系就是外键和关联表

先说结论：**在存储这一层，本体的关系和第三范式没有本质区别。** 企业里在用的本体产品，正是建在外键和关联表上面的。

Palantir Foundry 的文档写得很直白。定义一个 link type（两类对象之间的关系）时，一对一、一对多的关系用对象类型上的**外键**支撑，多对多的关系用一张 **join table 数据集**支撑。文档还专门打了个比方：link type 的定义"相当于两个数据集之间的 join"，一条 link"相当于 join 之后的一行"。

Fabric IQ 也一样。建关系类型时有一个"Use mapping table"开关：打开就指定一张关联表，比如用 `dimproducts` 里的 `ProductId` 和 `SupplierId` 两列定义"产品由谁供货"；不打开，就直接用两边实体表里对应的列连起来。

所以，本体并没有发明一种新的方式来存关系。

## 差别在"意思写在哪里"

同一个业务上的"设备"，放在数据库里和放在本体里，组织方式完全不同：

![同一个设备在第三范式与本体中的两种组织方式|900](../../asset/ontology-vs-3nf-equipment-2026-12-03.png)

左边是第三范式的做法。为了不冗余、更新时不出错，"设备"被拆进 `equipment` 和 `equipment_spec` 两张表，"部件和设备的关系"是一张 `part_equipment`。表怎么拆，由数据怎么存来决定。问题是：**`part_equipment` 到底是"组成"、"兼容"还是"备件清单"，表结构里看不出来**，只能去问建表的人，或者翻文档。

右边是本体的做法，按专家对业务的理解来组织：

- **类有定义，也有层级**：设备、变电站、部件各是一个类；"变压器是一种设备"，继承设备的全部属性。
- **关系有名字、有定义、有方向**："部件 —组成→ 设备"、"设备 —安装于→ 变电站"，两端必须是什么类，写得清清楚楚。
- **关系可以带约束**：一台设备最多安装于一个变电站。
- **再映射回原来的表**：本体里的"设备"绑定到 `equipment` 和 `equipment_spec` 两张表上，数据还留在原处。

我一开始的说法是"本体是一种比第三范式更松散的结构"，这个说法不准确。本体在**意思上反而更严格**：第三范式里只是一个表名、一个列名的东西，在本体里都要有定义。真正松开的，是它和物理存储之间的绑定：存储怎么拆表不影响本体怎么建模，本体改了也不用动表。

所以我现在的理解是：

> **本体是一层按业务含义组织、与存储结构解耦的语义层。它把专家对业务的理解——有哪些实体、什么属性、什么关系、什么约束——集中定义下来，映射到底层数据上，让报表、应用和 Agent 共用同一套理解。**

它沉淀的是**理解**，不一定是数据。Fabric IQ 的文档原话是，本体绑定数据时"without requiring the ontology to become a separate data store"，数据留在拥有它的系统里。Palantir 的做法不太一样，它会把数据索引进自己的对象存储，这一点放在[下一篇](Ontology系列02：本体能翻译成多少SQL.md)讲执行方式时再展开。

## 关系分两层维护

想清楚"关系怎么维护"，要先把关系拆成两层。Palantir 文档里的说法很好用：link type 是关系的 schema 定义，link 是这个关系的一个实例。

**第一层是关系的定义**，由人来管，变化慢。有哪些关系、含义是什么、两端是什么类、有什么约束，由领域专家和本体负责人维护。它应该像代码一样管：改动有评审，有版本。Fabric IQ 在这方面提供了命名版本和回滚；用它的 ontology agent 修改本体时，agent 只出提案，人看过之后切到 Act 模式才会写入，补丁会保留稳定的 ID，下游的查询不会因此失效。

**第二层是关系的实例**，也就是具体哪个连哪个。大部分是自动产生的，按来源分四种：

1. **从结构化数据映射**：绑定到外键或关联表，数据库一更新，关系就跟着更新。企业场景里这一类占比最大，不需要单独维护。
2. **从文档抽取**：GraphRAG、PIKE-RAG 做的就是这件事，用模型从文本里抽出实体和关系。抽出来的结果会出错，需要校验。
3. **由规则推出来**：比如"螺栓组成泵、泵组成机组"推出"螺栓属于机组"。这类推理能不能落到数据库上执行，是[下一篇](Ontology系列02：本体能翻译成多少SQL.md)的主题。
4. **专家手工补**：数据里没有、文档里也没写清楚的经验性关系，比如"这种故障通常先查这个部件"。

分开以后，客户的挑战就很清楚了：**第一层是他们已有的专家沉淀，第 2 种实例才是 GraphRAG 在做的事。** 现在的问题是，第 2 种没有受第一层约束：抽出来的关系既对不上专家的定义，也和第 1 种从数据库映射出来的关系连不起来。这部分放在 [GraphRAG 系列 01](../graph/GraphRAG系列01：GraphRAG的图和本体的图.md) 里细说。

## 两个容易说过头的地方

**统一 ID 不是本体带来的。** 我最初说"本体里一个实体有全局标识，多个系统的表都映射到同一个客户上"，好像这是本体的能力。其实把 ERP 里的客户和 CRM 里的客户认成同一个，是主数据管理和实体解析的工作，没有本体也可以做，很多企业早就在做。本体需要这个统一 ID，并且给它一个明确的位置：Palantir 每个对象类型都有主键；Fabric IQ 新版允许实体类型不设主键，但这样的实体进不了物化图。**统一 ID 是本体的前提，不是本体的产物。** ID 没统一，本体和 GraphRAG 两边的实体都对不上。

**加一种关系的物理成本，两边差不多。** 我还说过"数据库加关系要建表、迁移、改代码，本体加一个关系类型就行"，这也夸大了。数据库加一张关联表或一列，代价并不大；如果底层数据本来没有，两边都得先把数据造出来。真正的差别在**改完以后谁能用上**：

- **只改数据库**：新表的意思只有建表的人知道。报表、API、Notebook、Agent 各自去理解它，各自写 join，理解一不一致，全看运气。
- **在本体里加**：定义一次（名字、含义、绑定哪张表），所有下游通过同一层看到它。Fabric IQ 的文档把这一点作为本体的出发点："Instead of requiring every consumer to interpret tables, columns, measures, and joins independently, an ontology supplies reusable business concepts and source mappings across domains."

还有一种情况，本体确实更省事：数据早就在了，只是没人声明过这层关系。比如两张表本来就有共同的列，在本体里声明一下就能用，物理上什么都不用动。

## 回到 GraphRAG

一路追问下来，本体在技术上并不神秘：统一 ID 靠主数据管理，关系存储靠外键和关联表，加关系的物理成本也不高。它的价值是把"这些东西是什么意思、怎么连"**集中定义一次，让所有使用方共用**。客户说的"专家知识沉淀"，沉淀的就是这一层。

放回客户的场景：结构化数据那边，已经有专家理解的这一层；文档那边，GraphRAG 是让模型临时重新理解一遍，而且每次理解得都不太一样。下一步要做的，是让模型读文档时用上专家已经定好的那一层。

## 参考

- [Link types overview](https://www.palantir.com/docs/foundry/object-link-types/link-types-overview)、[Create a link type](https://www.palantir.com/docs/foundry/object-link-types/create-link-type)（Palantir Foundry 文档）
- [What is ontology (preview)?](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)、[Create relationship types](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-create-relationship-types)、[Use the ontology agent](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent)（Microsoft Fabric 文档）
- 相关文章：[Microsoft Fabric IQ 与本体论](../../Azure/fabricIQ/Microsoft-Fabric-IQ与本体论.md)、[Palantir Ontology 的工程实践](../../product/Palantir-Ontology的工程实践.md)、[本体论：从哲学到计算机科学](../../book/本体论：从哲学到计算机科学.md)
- 知识库：[Enterprise Ontology](../../wiki/concepts/enterprise-ontology.md)
