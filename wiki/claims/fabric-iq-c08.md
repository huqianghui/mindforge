---
title: "从语义模型一键生成本体的边界——表变实体类型、列变属性、已定义的关系变关系类型、DAX 度量变本体指标（公式仍由源模型维护）；生成后要手动复核实体键（尤其多键场景）、给关系类型绑定数据、重命名、整体复查，时序属性不自动建；\"下单客户还是付款客户\"这类角色歧义生成器不知道，要人确认；语义视图（预览）的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体"
id: fabric-iq-c08
tags:
  - wiki
  - claim
---

### Claim: 从语义模型一键生成本体的边界——表变实体类型、列变属性、已定义的关系变关系类型、DAX 度量变本体指标（公式仍由源模型维护）；生成后要手动复核实体键（尤其多键场景）、给关系类型绑定数据、重命名、整体复查，时序属性不自动建；"下单客户还是付款客户"这类角色歧义生成器不知道，要人确认；语义视图（预览）的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体
- **ID**：fabric-iq-c08
- **关于**：[[fabric-iq]]、[[semantic-layer]]、[[enterprise-ontology]]
- **关于关系**：[[semantic-layer]] `contrasts` [[fabric-iq]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：2026-12-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-16｜支持｜[learn.microsoft.com/en-us/fabric/iq/ontology/how-t](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-generate-from-semantic-models)
  - 官方文档｜2026-12-16｜支持｜[learn.microsoft.com/en-us/fabric/fundamentals/sema](https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-overview)
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
- **复核**：2026-12-16 核对——依据：Generate an ontology (preview) from semantic models https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-generate-from-semantic-models ：生成 "Entity types … that match the tables"、"Properties"、"Relationship types … that follow relationships defined in the semantic model"、"Metrics on entity types based on DAX measures"；"After generating an ontology, complete these actions manually: … Review entity type keys and add any that are missing, especially for multi-key scenarios. Bind relationship types to data. Rename …"、"doesn't create properties for time series data automatically"；Semantic views (preview) 概览 https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-overview ："open YAML format based on Apache Ossie (incubating)"、"creates a read-only Direct Lake on OneLake semantic model for DAX execution"、"creating ontologies from the generated model aren't supported"

> 这条补全了 [[enterprise-ontology]] "语义模型回答怎么算、本体回答是什么、Fabric IQ 从语义模型生成本体但不重新实现 DAX"一条的操作面：生成器能搬结构，搬不了身份与角色的判断。一个本体还能并入第二个语义模型，由 agent 归并重复实体、建跨模型关系。语义模型这一层见 [[semantic-layer]]，Ossie 版本碎片见 [[apache-ossie]]。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 产品与服务（预览）→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8ad62875
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 fabric-iq `contrasts` semantic-layer；se…→semantic-layer `contrasts` fabric-iq｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 d64cf340
