---
title: "同叫\"约束\"，四处执行者各不相同——OWL 公理参与开放世界推理（`hasKey` 合并同键对象、单值属性两个不同值才不一致，缺一条链接不报错）；SHACL 是封闭世界校验（`sh:minCount 1` 列出缺填记录）；Ossie 的 `requires` / `derived_by` 是交换时带着的表达式，由接收方决定怎么执行；Fabric IQ 的业务规则是给 Agent 读的自然语言，平台不执行；数据库 `UNIQUE` 则是写入时拒绝——三家写法不同，是因为 OWL 2 是逻辑语言、Ossie 是交换格式、Fabric IQ 是产品"
id: enterprise-ontology-c28
tags:
  - wiki
  - claim
---

### Claim: 同叫"约束"，四处执行者各不相同——OWL 公理参与开放世界推理（`hasKey` 合并同键对象、单值属性两个不同值才不一致，缺一条链接不报错）；SHACL 是封闭世界校验（`sh:minCount 1` 列出缺填记录）；Ossie 的 `requires` / `derived_by` 是交换时带着的表达式，由接收方决定怎么执行；Fabric IQ 的业务规则是给 Agent 读的自然语言，平台不执行；数据库 `UNIQUE` 则是写入时拒绝——三家写法不同，是因为 OWL 2 是逻辑语言、Ossie 是交换格式、Fabric IQ 是产品
- **ID**：enterprise-ontology-c28
- **关于**：[[enterprise-ontology]]、[[owl]]、[[apache-ossie]]、[[fabric-iq]]
- **关于关系**：[[enterprise-ontology]] `uses` [[owl]]；[[apache-ossie]] `part-of` [[enterprise-ontology]]；[[fabric-iq]] `implements` [[enterprise-ontology]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
  - 规范｜2026-12-28｜支持｜[OWL 2 结构规范](https://www.w3.org/TR/owl2-syntax/)｜HasKey：no two distinct (named) instances of CE can coincide on the values of all object property expressions and all data property expressions（只作用于具名个体）
  - 规范｜2026-12-28｜支持｜[SHACL 规范](https://www.w3.org/TR/shacl/)｜sh:MinCountConstraintComponent：If the number of value nodes is less than $minCount, there is a validation result
  - 规范｜2026-12-28｜支持｜[Ossie 规范变更记录](https://github.com/apache/ossie/blob/main/docs/spec_changes.md)｜#1207（待合并）：All requires entries must hold. derived_by entries are alternative rules whose results are unioned；A consumer that combined derived_by entries with AND … must change——执行仍在接收方
  - 官方文档｜2026-12-28｜支持｜[Fabric 本体业务规则文档](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules)｜Ontology doesn't run the rule against data or execute actions；ontology MCP 的 list_ontology_rules 只读，leaving it up to you to interpret and operationalize the rules
- **复核**：2026-12-28 确认——依据：[OWL 2 结构规范](https://www.w3.org/TR/owl2-syntax/)、[SHACL 规范](https://www.w3.org/TR/shacl/)、[Ossie 规范变更记录](https://github.com/apache/ossie/blob/main/docs/spec_changes.md)、[Fabric 本体业务规则文档](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules)

> 三者之间能转换一部分：Ossie 的 FOAF 示例把 `owl:equivalentClass` 原文存进 `annotations`——信息保住了，等价类推理要由能解释这条公理的工具来做；Fabric 语义视图的 YAML 基于 Ossie 旧草案的一个子集。所以"规则需要真正执行"时先问清楚由谁执行：推理机、SHACL 校验器、SQL，还是只给 Agent 读。OWL 一侧的身份推理与开放世界细节见 [[owl]]，Ossie 的约束模型与转换损失见 [[apache-ossie]]，Fabric IQ 规则只存不执行见 [[fabric-iq]]。


> 2026-12-28 复核补充：Ossie 规范变更记录 #1207（待合并）补上了多条表达式怎么组合——`requires` 全部都要成立，多条 `derived_by` 的结果取并集；执行仍交给接收方。Fabric IQ 的规则可以经本体 MCP 的 `list_ontology_rules` 读出，工具只读。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 理论 + 实测经验（HermiT 四种情况）+ 产品文档→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 388cfe69
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→enterprise-ontology `uses` owl；apache-o…｜不变｜边 Claim 归位：论断说明 [[enterprise-ontology]] `uses` [[owl]]；[[apache-ossie]] `part-of` [[enterprise-ontology]]；[[fabric-iq]] `implements` [[enterprise-ontology]]（2026-12-25 用户确认按预判写回）｜校验 87193236
- 2026-12-28 15:09｜/revalidate｜最近更新 2026-12-16→2026-12-28；复核 （无）→2026-12-28 确认——依据：[OWL 2 结构规范](https://…；新增证据 规范/支持、规范/支持、规范/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：OWL 2、SHACL 规范原句支持；Ossie 变更记录 #1207 补了组合语义、仍由接收方执行；Fabric 规则页写明不执行｜校验 df7f17bc
