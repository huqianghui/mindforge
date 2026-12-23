---
title: "Palantir Ontology 是语义与动作的操作层而非单纯数据库"
id: enterprise-ontology-c04
tags:
  - wiki
  - claim
---

### Claim: Palantir Ontology 是语义与动作的操作层而非单纯数据库
- **ID**：enterprise-ontology-c04
- **关于**：[[enterprise-ontology]]、[[semantic-layer]]
- **来源**：[[Palantir-Ontology的工程实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[palantir.com/docs/foundry/ontology/overview](https://palantir.com/docs/foundry/ontology/overview)｜Palantir 官方文档
  - 官方文档｜2026-11-07｜支持｜[palantir.com/docs/foundry/object-backend/overview](https://palantir.com/docs/foundry/object-backend/overview)｜Palantir 官方文档
  - 推断｜2026-04-13｜支持｜[[Palantir-Ontology的工程实践]]
- **复核**：2026-11-07 修订——依据：Palantir 文档 https://palantir.com/docs/foundry/ontology/overview 称 Ontology 是 operational layer 并含 semantic 与 kinetic 两类要素；https://palantir.com/docs/foundry/object-backend/overview 另有 Object databases 为对象建索引

> **原论断**：Palantir Ontology 是操作语义层而非数据库
>
> **修订说明（2026-11-07 修订）**：'不复制数据'过于绝对：Ontology 通过 backing datasource 映射，运行时由 object databases 索引对象数据；应改为'语义+动作的操作层，而非单纯数据库'
>
> 以下为原记录：
> 不复制数据，而是编码业务逻辑。将企业数据景观从"静态地图"升级为"实时导航系统"。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f9b515b1
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Palantir Ontology 是操作语义层而非数据库→Palantir Ontology 是语义与动作的操作层而非单纯数据库；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 db8cdc62
