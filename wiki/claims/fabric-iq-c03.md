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
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：ontology agent 文档 Current limitations："Polymorphic queries aren't supported. Querying a parent entity type doesn't automatically return instances of derived entity types. This limitation also applies through MCP."

> 问"设备"不会自动带上"变压器"。理论上查父类可以把各子类的表 UNION 起来（OBDA 的做法），Fabric IQ 目前没有这么做。
