---
title: "Palantir Ontology 是操作语义层而非数据库"
id: enterprise-ontology-c04
tags:
  - wiki
  - claim
---

### Claim: Palantir Ontology 是操作语义层而非数据库
- **ID**：enterprise-ontology-c04
- **关于**：[[enterprise-ontology]]、[[semantic-layer]]
- **来源**：[[Palantir-Ontology的工程实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Palantir 文档 https://palantir.com/docs/foundry/ontology/overview 称 Ontology 是 operational layer 并含 semantic 与 kinetic 两类要素；https://palantir.com/docs/foundry/object-backend/overview 另有 Object databases 为对象建索引

> **现行结论（2026-11-07 修订）**：'不复制数据'过于绝对：Ontology 通过 backing datasource 映射，运行时由 object databases 索引对象数据；应改为'语义+动作的操作层，而非单纯数据库'
>
> 以下为原记录：
> 不复制数据，而是编码业务逻辑。将企业数据景观从"静态地图"升级为"实时导航系统"。
