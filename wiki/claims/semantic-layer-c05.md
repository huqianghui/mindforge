---
title: "语义模型这一层的版图分三列——开放标准是 Ossie 核心规范（含查询语义草案）；开源实现有 dbt MetricFlow（Apache-2.0）、Cube Core、Malloy；Fabric 上是 Power BI 语义模型（DAX）与语义视图（预览）——语义视图的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体"
id: semantic-layer-c05
tags:
  - wiki
  - claim
---

### Claim: 语义模型这一层的版图分三列——开放标准是 Ossie 核心规范（含查询语义草案）；开源实现有 dbt MetricFlow（Apache-2.0）、Cube Core、Malloy；Fabric 上是 Power BI 语义模型（DAX）与语义视图（预览）——语义视图的 YAML 基于 Ossie 0.2.0.dev0 子集，发布后生成只读的 Direct Lake 语义模型执行 DAX，目前不能从这种生成的模型再建本体
- **ID**：semantic-layer-c05
- **关于**：[[semantic-layer]]、[[apache-ossie]]
- **关于关系**：[[apache-ossie]] `implements` [[semantic-layer]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：2026-12-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-16｜支持｜[learn.microsoft.com/en-us/fabric/fundamentals/sema](https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-overview)
  - 官方文档｜2026-12-16｜支持｜[learn.microsoft.com/en-us/fabric/fundamentals/sema](https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-yaml-reference)
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
- **复核**：2026-12-16 核对——依据：Semantic views (preview) 概览 https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-overview ："It uses an open YAML format based on Apache Ossie (incubating). Fabric supports selected constructs"；"publishing a view creates a read-only Direct Lake on OneLake semantic model for DAX execution"；限制一节 "XMLA endpoint access and creating ontologies from the generated model aren't supported"；YAML 参考 https://learn.microsoft.com/en-us/fabric/fundamentals/semantic-views-yaml-reference 示例声明 `version: 0.2.0.dev0`，并写明 "supported constructs, file composition, and expression requirements differ from the Apache Ossie core specification"

> 语义视图只在 lakehouse 里建，定义文件存 OneLake，视图的 YAML 是事实来源、生成的模型只读。它说明微软在语义模型这一层接的是 Ossie，但接的是旧草案的子集——Ossie 规范已写明没有 0.2.0 正式版、声明 `0.2.0.dev0` 的文档都要改成 `0.3.0.dev0`，版本碎片见 [[apache-ossie]]。本体一侧的 Fabric IQ 怎么从 Power BI 语义模型生成本体见 [[fabric-iq]]。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务（预览功能，时效性强）→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6b4ea01b
