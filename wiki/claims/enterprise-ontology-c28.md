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
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论 + 实测经验（HermiT 四种情况）+ 产品文档

> 三者之间能转换一部分：Ossie 的 FOAF 示例把 `owl:equivalentClass` 原文存进 `annotations`——信息保住了，等价类推理要由能解释这条公理的工具来做；Fabric 语义视图的 YAML 基于 Ossie 旧草案的一个子集。所以"规则需要真正执行"时先问清楚由谁执行：推理机、SHACL 校验器、SQL，还是只给 Agent 读。OWL 一侧的身份推理与开放世界细节见 [[owl]]，Ossie 的约束模型与转换损失见 [[apache-ossie]]，Fabric IQ 规则只存不执行见 [[fabric-iq]]。
