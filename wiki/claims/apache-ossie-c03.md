---
title: "Ossie 的约束建立在函数依赖与逻辑表达式上——`ManyToOne` 表示\"至多一个\"（每个订单至多一个下单日，多张订单可同一天下单），要求\"每个都有\"得另加存在性约束 `requires`；三元以上关系表示前 n−1 个角色决定第 n 个；官方验证器会提示 `requires` 和 `derived_by` 里的表达式不做语法检查，这类表达式跨工具怎么执行曾在规范仓库专门讨论"
id: apache-ossie-c03
tags:
  - wiki
  - claim
---

### Claim: Ossie 的约束建立在函数依赖与逻辑表达式上——`ManyToOne` 表示"至多一个"（每个订单至多一个下单日，多张订单可同一天下单），要求"每个都有"得另加存在性约束 `requires`；三元以上关系表示前 n−1 个角色决定第 n 个；官方验证器会提示 `requires` 和 `derived_by` 里的表达式不做语法检查，这类表达式跨工具怎么执行曾在规范仓库专门讨论
- **ID**：apache-ossie-c03
- **关于**：[[apache-ossie]]、[[owl]]
- **关于关系**：[[apache-ossie]] `contrasts` [[owl]]；[[owl]] `contrasts` [[apache-ossie]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.7
- **状态**：active
- **证据类型**：开放规范 + 实测经验（验证器提示）
- **复核**：2026-12-16 核对——依据：apache/ossie issue #361 "Ontology expression language: semantics and interoperability considerations"，2026-12-16 查看状态为 closed（文章成文时写"还在讨论"，结论以仓库当前讨论为准）

> 这与 OWL 的差别是：OWL 的基数和键会参与推理（见 [[owl]] 的 `hasKey` 身份推理），Ossie 的多重性与 `requires` 是交换时带着的声明，谁来校验、怎么校验由接收方定——SHACL 转换器把它们变成属性形状上的计数（见下面转换器一条）。
