---
title: "映射是本体和数据之间独立的一层，而且要分两步——语义模型的 `source` / `expression` 做\"物理列 → 分析字段\"，映射才做\"分析模型里的记录或字段 → 本体里的对象、身份和角色\"；开放标准是 R2RML / RML（Ossie 另有映射文档），开源实现如 Ontop 把 SPARQL 改写成 SQL、RMLMapper，Fabric IQ 里对应数据绑定（backing table、列映射、junction table）；几个来源各有内部键时还要一步对照或实体解析"
id: enterprise-ontology-c27
tags:
  - wiki
  - claim
---

### Claim: 映射是本体和数据之间独立的一层，而且要分两步——语义模型的 `source` / `expression` 做"物理列 → 分析字段"，映射才做"分析模型里的记录或字段 → 本体里的对象、身份和角色"；开放标准是 R2RML / RML（Ossie 另有映射文档），开源实现如 Ontop 把 SPARQL 改写成 SQL、RMLMapper，Fabric IQ 里对应数据绑定（backing table、列映射、junction table）；几个来源各有内部键时还要一步对照或实体解析
- **ID**：enterprise-ontology-c27
- **关于**：[[enterprise-ontology]]、[[apache-ossie]]、[[semantic-layer]]
- **关于关系**：[[semantic-layer]] `part-of` [[enterprise-ontology]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]

> 本体只说"支付对应一张订单"，没说数据里哪一列表达这件事——那是映射的工作。真实源列 `txn_id` 先在语义模型里暴露成 `payments.payment_id`，映射再用它识别 `Payment`。这一条把上面"OntologyBench 三层"里的 M 层单独说清，也和"统一 ID 是本体的前提"一条衔接：实体解析发生在映射之前。Ossie 映射文档的写法见 [[apache-ossie]]。OBDA / Ontop 本身仍只有对照表一行，不单独建页。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 理论 + 开放规范对照→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7286de38
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→semantic-layer `part-of` enterprise-ont…｜不变｜边 Claim 归位：论断说明 [[semantic-layer]] `part-of` [[enterprise-ontology]]（2026-12-25 用户确认按预判写回）｜校验 5b5b25ca
