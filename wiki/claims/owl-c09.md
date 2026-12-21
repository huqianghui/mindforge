---
title: "OWL 的属性只有二元——\"付款、发票、金额\"这样的三元关系按 W3C 多元关系模式引入一个中间类（`PaymentAllocation`），用三条属性表达三个角色，再用 `hasKey` 声明复合身份；OWL 2 适合做 O 层（形式语义、一致性检查、推隐含关系），它不管指标口径（仍由 SQL、DAX 或语义模型定义），也不管数据从哪来（关系表到 RDF 的映射另配，如 W3C 的 R2RML）"
id: owl-c09
tags:
  - wiki
  - claim
---

### Claim: OWL 的属性只有二元——"付款、发票、金额"这样的三元关系按 W3C 多元关系模式引入一个中间类（`PaymentAllocation`），用三条属性表达三个角色，再用 `hasKey` 声明复合身份；OWL 2 适合做 O 层（形式语义、一致性检查、推隐含关系），它不管指标口径（仍由 SQL、DAX 或语义模型定义），也不管数据从哪来（关系表到 RDF 的映射另配，如 W3C 的 R2RML）
- **ID**：owl-c09
- **关于**：[[owl]]、[[apache-ossie]]、[[fabric-iq]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：规范（W3C 多元关系模式）+ 实例

> 中间类的写法：`:P10-I01 a :PaymentAllocation ; :allocationPayment :P10 ; :allocationInvoice :I01 ; :allocationAmount 80.00`，`rdfs:subClassOf` 两条 `someValuesFrom` 限制要求分摊必须指向一笔支付和一张发票。对照 [[apache-ossie]]：Ossie 的关系可以直接是多元的，前 n−1 个角色决定第 n 个；对照 [[fabric-iq]]：新版本体里要在关系上保留金额，就把分摊表做成实体而不是 junction table。三家为什么写法不同见 [[enterprise-ontology]]。
