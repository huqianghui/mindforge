---
title: "Ossie 是交换格式而非逻辑语言——前身 OSI 的核心是在 BI、AI 工具之间交换语义模型，因为光统一模型结构仍不知道两个字段是不是同一业务身份，工作组才加了本体与映射两份文档；支持本体和映射的 PR 于 2026-05-29 合入，项目 2026-06-22 进入 Apache 孵化，是两条不同的时间线"
id: apache-ossie-c01
tags:
  - wiki
  - claim
---

### Claim: Ossie 是交换格式而非逻辑语言——前身 OSI 的核心是在 BI、AI 工具之间交换语义模型，因为光统一模型结构仍不知道两个字段是不是同一业务身份，工作组才加了本体与映射两份文档；支持本体和映射的 PR 于 2026-05-29 合入，项目 2026-06-22 进入 Apache 孵化，是两条不同的时间线
- **ID**：apache-ossie-c01
- **关于**：[[apache-ossie]]、[[owl]]、[[fabric-iq]]、[[semantic-layer]]
- **关于关系**：[[apache-ossie]] `contrasts` [[owl]]；[[apache-ossie]] `implements` [[semantic-layer]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：2026-12-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-16｜支持｜[incubator.apache.org/projects/ossie.html](https://incubator.apache.org/projects/ossie.html)｜项目官方
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
- **复核**：2026-12-16 核对——依据：GitHub API apache/ossie PR #133 "Add support for ontologies and schema mappings from semantic models to ontologies" `merged_at: 2026-05-29`；Apache Incubator 项目页 https://incubator.apache.org/projects/ossie.html "2026-06-22 Project enters incubation"，页面仍写原名 Open Semantic Interchange

> 三份文档分别回答三个问题：语义模型管数据从哪来、一行代表什么、表怎么连、度量怎么算；本体管业务概念、对象身份、角色、关系和约束；映射管分析模型里的哪条记录或字段识别本体里的哪个对象、承担哪个角色。OWL 回答的是"给定这些事实和公理，还能推出什么、有没有矛盾"（见 [[owl]]）；Fabric IQ 是产品，三个能力层"通过两个核心 item 交付"（见 [[fabric-iq]]）。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 开放规范与项目记录→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 20f0b590
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 apache-ossie `contrasts` owl；owl `contr…→apache-ossie `contrasts` owl；apache-oss…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 8d8253d0
