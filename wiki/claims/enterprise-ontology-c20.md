---
title: "语义模型回答\"怎么算\"，本体回答\"是什么\"——度量值是查询时按筛选条件现算的统计口径，不是实体属性；Fabric IQ 能从语义模型生成本体，但不重新实现 DAX，度量值挂到实体上成为指标"
id: enterprise-ontology-c20
tags:
  - wiki
  - claim
---

### Claim: 语义模型回答"怎么算"，本体回答"是什么"——度量值是查询时按筛选条件现算的统计口径，不是实体属性；Fabric IQ 能从语义模型生成本体，但不重新实现 DAX，度量值挂到实体上成为指标
- **ID**：enterprise-ontology-c20
- **关于**：[[enterprise-ontology]]、[[fabric-iq]]、[[semantic-layer]]
- **关于关系**：[[fabric-iq]] `implements` [[enterprise-ontology]]；[[semantic-layer]] `part-of` [[enterprise-ontology]]
- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]
- **首次出现**：2026-12-05
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-05｜支持｜[[Ontology系列02：本体能翻译成多少SQL]]
  - 官方文档｜2026-12-28｜支持｜[Fabric 本体总览](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)｜The source semantic model remains the owner of the DAX expression, while ontology retains the metric's source and business context；新版还带过来 calculated columns
  - 官方文档｜2026-12-28｜支持｜[Fabric 本体指标文档](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-metrics)｜Each measure appears as a metric under the entity for the table you defined it on. Today the mapping is one entity to one table, even when a measure's DAX references multiple tables。正文"绑定语义模型的实体进不了物化图"本轮未核
- **复核**：2026-12-28 确认——依据：[Fabric 本体总览](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)、[Fabric 本体指标文档](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-metrics)
- **漂移复核**：2026-12-13 确认——来源文章 12-11 只补了 OWL 命名与译名两段、把"描述本体的标准语言"改为"写本体的标准语言"，本条内容不受影响

> 在微软语境里，语义模型指 Power BI / Fabric 的一类项目（2023 年 11 月前叫数据集，改名不改对象，底层是 Analysis Services 表格模型）：事实表、维度表、表间关系，加一组为报表服务的计算。它不只给 Power BI 报表用，Excel、XMLA 工具、Fabric notebook、data agent 与本体都能读；离开微软语境，"语义模型 / 语义层"是更宽的概念（dbt Semantic Layer、Cube、LookML 同类）。DAX 是写这些计算的公式语言（2009 年随 PowerPivot 推出，部分从 MDX 演化而来；DAX 而非 DAE 的缩写理由微软无正式说法，文中是推测）。属性是某台设备自己的值（额定功率），度量值是对一批设备算出的口径（华东区上月故障率）。文档原话"the source semantic model remains the owner of the DAX expression"，本体只记这个指标挂在哪个实体上、业务含义是什么，好让 agent 用组织定好的口径而不是自己再算。把知识库也建成本体时：概念、文章、Claim 是实体放 lakehouse 绑定，计数类做成度量值挂上去——但绑定语义模型的实体进不了物化图，简单计数 agent 生成聚合 SQL 也能答，做成度量值的意义在于口径固定。


> 2026-12-28 复核补充：度量值挂在定义它的那张表对应的实体上，目前一个实体对一张表，DAX 引用了多张表也只挂一个实体。"绑定语义模型的实体进不了物化图"这一句本轮没有复核。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8af1fd37
- 2026-12-28 15:09｜/revalidate｜最近更新 2026-12-13→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Fabric 本体总览](https:/…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方文档原句支持语义模型保有 DAX、度量值作为指标挂到实体；补一对一挂接限制｜校验 a2a24442
