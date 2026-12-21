---
title: "加一种关系的物理成本两边差不多，真正的差别是改完以后下游能不能共用同一套定义；数据早就在、只差一次声明时，本体确实更省事"
id: enterprise-ontology-c18
tags:
  - wiki
  - claim
---

### Claim: 加一种关系的物理成本两边差不多，真正的差别是改完以后下游能不能共用同一套定义；数据早就在、只差一次声明时，本体确实更省事
- **ID**：enterprise-ontology-c18
- **关于**：[[enterprise-ontology]]
- **来源**：[[Ontology系列01：本体不只是外键]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论

> 数据库加一张关联表或一列代价不大；底层数据本来没有时两边都得先把数据造出来。只改数据库，新表的意思只有建表的人知道，报表、API、Notebook、Agent 各自理解、各自写 join；在本体里定义一次（名字、含义、绑定哪张表），所有下游通过同一层看到它。Fabric IQ 文档把这作为本体的出发点："Instead of requiring every consumer to interpret tables, columns, measures, and joins independently, an ontology supplies reusable business concepts and source mappings across domains."
