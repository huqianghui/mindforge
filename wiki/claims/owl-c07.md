---
title: "`owl:hasKey` 会产生身份推理，和数据库 `UNIQUE` 拒绝写入不同——两个不同的 IRI 只要键值相同，推理机就认为它们是同一个对象；键相同、单值属性取值不同时才不一致。HermiT 四种情况：原样一致；加一条键同金额同的重复分摊仍一致（两个名字被认作同一个分摊）；键同金额一个 80 一个 81 不一致（合并后的对象有两个不同的单值金额）；加一笔没写订单的支付仍一致"
id: owl-c07
tags:
  - wiki
  - claim
---

### Claim: `owl:hasKey` 会产生身份推理，和数据库 `UNIQUE` 拒绝写入不同——两个不同的 IRI 只要键值相同，推理机就认为它们是同一个对象；键相同、单值属性取值不同时才不一致。HermiT 四种情况：原样一致；加一条键同金额同的重复分摊仍一致（两个名字被认作同一个分摊）；键同金额一个 80 一个 81 不一致（合并后的对象有两个不同的单值金额）；加一笔没写订单的支付仍一致
- **ID**：owl-c07
- **关于**：[[owl]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：2026-12-16
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 规范｜2026-12-16｜支持｜[w3.org/TR/owl2-syntax/#Keys](https://www.w3.org/TR/owl2-syntax/#Keys)
  - 本人实测｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]｜n=4（hasKey 四种情况用 HermiT 推理机逐一跑过）
- **复核**：2026-12-16 核对——依据：W3C OWL 2 Structural Specification §9.5 Keys https://www.w3.org/TR/owl2-syntax/#Keys ："no two distinct (named) instances of CE can coincide on the values of all object property expressions OPE_i and all data property expressions DPE_j"；键公理只对本体里显式命名的个体生效，这是它与 `InverseFunctionalObjectProperty` 的主要差别

> 例子：`:PaymentAllocation` 声明 `owl:hasKey ( :allocationPayment :allocationInvoice )`，`:allocationAmount` 是 `owl:FunctionalProperty`。`hasKey` 的作用是"认同"而不是"拒绝"：想在写入时阻止重复，仍要靠数据库的 `UNIQUE`；想在 RDF 图上发现同键记录，SHACL 的 `sh:maxCount` 一类校验才是报错的那一边。两套机制各有用途，不能互相替代。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 实测经验（作者用 HermiT 跑四种情况）+ 规范→（删）；时效类别 （无）→实测经验；新增证据 规范/支持、本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9fe88a56
