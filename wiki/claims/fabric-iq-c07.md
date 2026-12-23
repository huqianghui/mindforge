---
title: "新版本体的键只能是单值、一张表只能有一种绑定用途——`keyProperty` 只能写一个属性（规范写明 scalar and singular），复合身份要在上游生成稳定键；同一张表不能既是某个实体的 backing table、又是关系的 junction table，否则报 `BackingTableBoundMoreThanOnce`；要在关系上保留属性（如分摊金额），就把中间表做成实体，用两条有向关系连两端"
id: fabric-iq-c07
tags:
  - wiki
  - claim
---

### Claim: 新版本体的键只能是单值、一张表只能有一种绑定用途——`keyProperty` 只能写一个属性（规范写明 scalar and singular），复合身份要在上游生成稳定键；同一张表不能既是某个实体的 backing table、又是关系的 junction table，否则报 `BackingTableBoundMoreThanOnce`；要在关系上保留属性（如分摊金额），就把中间表做成实体，用两条有向关系连两端
- **ID**：fabric-iq-c07
- **关于**：[[fabric-iq]]、[[owl]]、[[apache-ossie]]
- **关于关系**：[[fabric-iq]] `uses` [[apache-ossie]]；[[fabric-iq]] `contrasts` [[owl]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：2026-12-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-16｜支持｜[learn.microsoft.com/en-us/rest/api/fabric/articles](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/ontology-definition)
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
- **复核**：2026-12-16 核对——依据：Ontology (new) item definition https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/ontology-definition ：`keyProperty` "The single property that uniquely identifies an entity. Scalar and singular — a repeated keyProperty line or a comma-separated list is rejected"；`backingConfiguration.table` "The junction table must not also be an entity's backingTable — a table bound both ways is rejected with BackingTableBoundMoreThanOnce"；关系有 `relationship`（TOM 表关系）与 `table`（junction 表）两种互斥的实现方式

> 文章示例：`allocation_key` 编码"付款 + 发票"，`order_line_key` 编码"订单 + 行号"，金额用整数分（80 元写成 `8000`）。对照 [[owl]]：那边复合身份用 `owl:hasKey` 声明、由推理机认同；对照 [[apache-ossie]]：`identify_by` 可以引用多条关系。图物化的限制（只接湖仓 / 镜像库 Delta 表，绑定 Power BI 语义模型或多 backing table 的实体和关系不能进图，刷新时重新载入）与上面"图执行是可选层"一条一致，文章再次确认。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 产品与服务（文章的 TMDL 示例未在 Fabric 工作区部署，按 Lear…→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9e57041f
