---
title: "本体与 GraphRAG 的图是\"有栏目没内容\"与\"有内容没栏目\"——知识图谱领域本有类型层与事实层之分（TBox / ABox），GraphRAG 为省掉专家建模有意把 schema 做弱"
id: graphrag-c02
tags:
  - wiki
  - claim
---

### Claim: 本体与 GraphRAG 的图是"有栏目没内容"与"有内容没栏目"——知识图谱领域本有类型层与事实层之分（TBox / ABox），GraphRAG 为省掉专家建模有意把 schema 做弱
- **ID**：graphrag-c02
- **关于**：[[graphrag]]、[[enterprise-ontology]]
- **关于关系**：[[enterprise-ontology]] `contrasts` [[graphrag]]
- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-03｜支持｜[[GraphRAG系列01：GraphRAG的图和本体的图]]

> "本体是骨架、GraphRAG 是血肉"的比喻经不起追问：GraphRAG 里根本没有 schema。更准确的类比是：本体像登记表的栏目设计（有哪几栏、每栏填什么、哪些必填），本身不含任何一台具体设备；GraphRAG 的图像一堆手写便条，信息多但格式不统一，两张便条说的是不是同一件事、同一种关系，机器判断不了。Wikidata 的每个关系有编号和定义（P31 = "是……的一个实例"），图数据库的节点标签与关系类型也是一层轻量 schema——GraphRAG 只给实体类型列表、关系用文字描述，是有意的取舍而不是领域常态。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e0cc5ac2
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 graphrag `contrasts` enterprise-ontolog…→enterprise-ontology `contrasts` graphrag｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 19113c86
