---
title: "继承能建模但不能多态查询——查父类型不会自动返回派生类型的实例，经 MCP 查询也一样；层级多的本体要专门设计\"按父类提问\"的测试题"
id: fabric-iq-c03
tags:
  - wiki
  - claim
---

### Claim: 继承能建模但不能多态查询——查父类型不会自动返回派生类型的实例，经 MCP 查询也一样；层级多的本体要专门设计"按父类提问"的测试题
- **ID**：fabric-iq-c03
- **关于**：[[fabric-iq]]
- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-03｜支持｜[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
  - 官方文档｜2026-12-03｜支持｜[learn.microsoft.com/en-us/fabric/iq/ontology/how-t](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent)｜ontology agent 限制说明原文：Polymorphic queries aren't supported
- **复核**：2026-12-06 确认——依据：ontology agent 文档 Current limitations："Polymorphic queries aren't supported. Querying a parent entity type doesn't automatically return instances of derived entity types. This limitation also applies through MCP."

> 问"设备"不会自动带上"变压器"。理论上查父类可以把各子类的表 UNION 起来（OBDA 的做法），Fabric IQ 目前没有这么做。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6033380a
