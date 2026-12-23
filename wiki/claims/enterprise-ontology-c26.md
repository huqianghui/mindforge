---
title: "同一组数据分四问、落在四层上——\"报表算几笔\"是语义模型（粒度与口径）、\"这笔付款对应哪张订单\"是本体与映射（身份、角色、关系；哪列识别哪个对象）、\"分摊了多少\"是 OWL 的三元关系与身份推理、\"从订单走到发票\"是实例图（明确的边、先物化）；口径不统一先做语义模型，多来源多标识、角色歧义或多应用复用时本体与映射才有价值，多跳路径再看图，规则要执行先问由谁执行"
id: enterprise-ontology-c26
tags:
  - wiki
  - claim
---

### Claim: 同一组数据分四问、落在四层上——"报表算几笔"是语义模型（粒度与口径）、"这笔付款对应哪张订单"是本体与映射（身份、角色、关系；哪列识别哪个对象）、"分摊了多少"是 OWL 的三元关系与身份推理、"从订单走到发票"是实例图（明确的边、先物化）；口径不统一先做语义模型，多来源多标识、角色歧义或多应用复用时本体与映射才有价值，多跳路径再看图，规则要执行先问由谁执行
- **ID**：enterprise-ontology-c26
- **关于**：[[enterprise-ontology]]、[[semantic-layer]]、[[owl]]、[[fabric-iq]]
- **关于关系**：[[semantic-layer]] `part-of` [[enterprise-ontology]]；[[enterprise-ontology]] `uses` [[owl]]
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

> 例子只有两张订单：A123 两笔成功扣款（¥80、¥40，分别分摊给发票 I01、I02），B456 一次失败尝试。四个问题的答案分别是：12 月 1 日"至少一笔成功扣款的订单数"是 1 不是 2（见 [[semantic-layer]]）；`Payment` 与 `Order` 是两种东西、`OrderLine` 要按"所属订单 + 行号"识别、失败的 P12 仍是一次 `Payment`（本体），`merchant_order_ref` 指向按订单号识别的 `Order`（映射）；"P10 给 I01 分摊 80"是三元关系，OWL 用中间类 `PaymentAllocation` 加 `hasKey` 表达（见 [[owl]]）；`Order → Payment → PaymentAllocation → Invoice` 是路径查询，要实例之间有明确的边（Fabric 要先物化，见 [[fabric-iq]]）。对单表、单报表引入一个只有 `Order` 和日期的本体，收益通常有限。另外，"三层"的切法各家不同：OntologyBench 的 S 层含文件怎么解析、怎么整形，Fabric IQ 概览的"三个能力层"是产品架构，与这里的四层只部分对应，名字相同、切法不完全一样。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 理论（作者手算示例贯穿，Ossie 文件经官方验证器、OWL 文件经 Herm…→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d81035de
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 semantic-layer `part-of` enterprise-ont…→semantic-layer `part-of` enterprise-ont…｜不变｜关系类型按用户裁决改写：owl part-of enterprise-ontology｜校验 ce490c87
