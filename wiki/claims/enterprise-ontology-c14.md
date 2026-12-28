---
title: "存储这一层，本体的关系和第三范式没有本质区别——Palantir 的 link type 一对一、一对多用外键支撑，多对多用 join table 数据集；Fabric IQ 建关系时可指定一张 mapping table，不指定就用两边实体表的列直接连"
id: enterprise-ontology-c14
tags:
  - wiki
  - claim
---

### Claim: 存储这一层，本体的关系和第三范式没有本质区别——Palantir 的 link type 一对一、一对多用外键支撑，多对多用 join table 数据集；Fabric IQ 建关系时可指定一张 mapping table，不指定就用两边实体表的列直接连
- **ID**：enterprise-ontology-c14
- **关于**：[[enterprise-ontology]]、[[fabric-iq]]
- **关于关系**：[[fabric-iq]] `implements` [[enterprise-ontology]]
- **来源**：[[Ontology系列01：本体不只是外键]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-03｜支持｜[[Ontology系列01：本体不只是外键]]
  - 官方文档｜2026-12-28｜支持｜[Palantir Link types 文档](https://www.palantir.com/docs/foundry/object-link-types/link-types-overview/)｜In the case of link types where object types are related with a many-to-many cardinality, datasources back the link types themselves；link type 类比两个数据集之间的 join
  - 官方文档｜2026-12-28｜支持｜[Fabric 本体建关系类型文档](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-create-relationship-types)｜Use mapping table switch：If you have a table in your data source that establishes a relationship … Otherwise, the relationship directly relates a column in the origin entity data source with a column in the target entity data source；例子 dimproducts 的 ProductId / SupplierId
- **复核**：2026-12-28 确认——依据：[Palantir Link types 文档](https://www.palantir.com/docs/foundry/object-link-types/link-types-overview/)、[Fabric 本体建关系类型文档](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-create-relationship-types)

> Palantir 文档打的比方：link type 的定义"相当于两个数据集之间的 join"，一条 link"相当于 join 之后的一行"。Fabric IQ 的"Use mapping table"开关例子是用 `dimproducts` 的 `ProductId` 与 `SupplierId` 定义"产品由谁供货"。本体没有发明一种新的方式来存关系。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c2f8db00
- 2026-12-28 15:09｜/revalidate｜最近更新 2026-12-06→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Palantir Link types …；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Palantir 多对多由数据源支撑 link、link 类比 join；Fabric mapping table 开关与直连两种方式均有官方文档原句｜校验 5be18ae1
