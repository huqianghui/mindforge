---
title: "三份文档各管一层，映射也要分两层——语义模型的 `source` / `expression` 已经在做\"物理列 → 分析字段\"，映射文档做的是下一步\"分析模型里的记录或字段 → 本体里的对象、身份和角色\"（`concept_mappings` / `object_mappings` / `link_mappings`）；几个来源各有内部键时还需要一个对照或实体解析步骤"
id: apache-ossie-c02
tags:
  - wiki
  - claim
---

### Claim: 三份文档各管一层，映射也要分两层——语义模型的 `source` / `expression` 已经在做"物理列 → 分析字段"，映射文档做的是下一步"分析模型里的记录或字段 → 本体里的对象、身份和角色"（`concept_mappings` / `object_mappings` / `link_mappings`）；几个来源各有内部键时还需要一个对照或实体解析步骤
- **ID**：apache-ossie-c02
- **关于**：[[apache-ossie]]、[[enterprise-ontology]]、[[semantic-layer]]
- **关于关系**：[[apache-ossie]] `part-of` [[enterprise-ontology]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：2026-12-15
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]｜步骤：作者写的三份 Ossie 示例文件经官方验证器验证通过

> 文章示例：真实源列 `txn_id` 先在语义模型里暴露成 `payments.payment_id`，映射再用它识别 `Payment`；`merchant_order_ref` 指向按订单编号识别的 `Order(A123)`。映射文档用 `semantic_model_ref` 和 `ontology_ref` 引用另外两份文档。本体文档里一条关系写在第一个角色的概念下（`Payment.order`），`identify_by` 引用关系声明身份，`verbalizes` 给出人能读懂的说法。这和 [[enterprise-ontology]] "统一 ID 是本体的前提，不是本体的产物"一条对得上：Ossie 把实体解析留在映射之前。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 实测经验（作者三份文件经官方验证器 `0.3.0.dev0` 验证通过）→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c5761f04
