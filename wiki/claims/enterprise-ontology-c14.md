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
- **最近更新**：2026-12-06
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-03｜支持｜[[Ontology系列01：本体不只是外键]]

> Palantir 文档打的比方：link type 的定义"相当于两个数据集之间的 join"，一条 link"相当于 join 之后的一行"。Fabric IQ 的"Use mapping table"开关例子是用 `dimproducts` 的 `ProductId` 与 `SupplierId` 定义"产品由谁供货"。本体没有发明一种新的方式来存关系。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c2f8db00
