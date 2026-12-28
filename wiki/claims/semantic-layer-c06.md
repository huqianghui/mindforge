---
title: "OntologyBench 把语义层算进企业本体的三层之一（S 层：文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值），下游实验显示 S、M 层准确比 O 层丰富更重要；但\"三层\"的切法各家不同——Ontology 04 的 S 层不含文件解析与整形，Fabric IQ 概览的\"三个能力层\"是产品架构，名字相同、切法不完全一样"
id: semantic-layer-c06
tags:
  - wiki
  - claim
---

### Claim: OntologyBench 把语义层算进企业本体的三层之一（S 层：文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值），下游实验显示 S、M 层准确比 O 层丰富更重要；但"三层"的切法各家不同——Ontology 04 的 S 层不含文件解析与整形，Fabric IQ 概览的"三个能力层"是产品架构，名字相同、切法不完全一样
- **ID**：semantic-layer-c06
- **关于**：[[semantic-layer]]、[[ontology-learning]]、[[fabric-iq]]
- **关于关系**：[[semantic-layer]] `contrasts` [[fabric-iq]]
- **来源**：[[2026-12-14-LLM能把本体建到哪一步]]、[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-16
- **最近核实**：2026-12-14
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-14｜支持｜[[2026-12-14-LLM能把本体建到哪一步]]
  - 推断｜2026-12-14｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
  - 实验论文｜2026-12-14｜支持｜[OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data](https://arxiv.org/abs/2612.10226)｜论文原文；阅读笔记见来源

> OntologyBench 的 S 层把原始数据湖需要的解析规则、非等值连接、编码含义、条件映射放在 Ossie 的 `custom_extensions` 下（该论文引用的是 `0.2.0.dev0` 草案）；"自建本体无显著收益且会负迁移、核验本体人人受益"的结论见 [[ontology-learning]]。Fabric IQ 概览说三个能力层"通过两个核心 item 交付"：本体（预览）和语义模型——OneLake 是数据底座，Power BI 语义模型承载分析和度量，本体提供实体、属性、关系、规则和源绑定。读到"三层"时先问是哪一家的切法。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 实验论文（定义与结果）+ 判断（切法对照）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 29983a11
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 semantic-layer `contrasts` fabric-iq；fa…→semantic-layer `contrasts` fabric-iq｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 b9a596af
