---
title: "\"语义模型 / 语义层\"的所指在微软语境内外不同——微软语境指 Power BI / Fabric 的一类项目（2023 年 11 月前叫数据集，底层是 Analysis Services 表格模型，计算用 DAX）；离开微软语境是更宽的指标层（dbt Semantic Layer / MetricFlow、Cube、Malloy、LookML）；Apache Ossie 核心规范把它写成 `datasets` / `relationships` / `fields` / `metrics` 四块"
id: semantic-layer-c04
tags:
  - wiki
  - claim
---

### Claim: "语义模型 / 语义层"的所指在微软语境内外不同——微软语境指 Power BI / Fabric 的一类项目（2023 年 11 月前叫数据集，底层是 Analysis Services 表格模型，计算用 DAX）；离开微软语境是更宽的指标层（dbt Semantic Layer / MetricFlow、Cube、Malloy、LookML）；Apache Ossie 核心规范把它写成 `datasets` / `relationships` / `fields` / `metrics` 四块
- **ID**：semantic-layer-c04
- **关于**：[[semantic-layer]]
- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]、[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-05
- **最近更新**：2026-12-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务 + 开放规范
- **复核**：2026-12-16 核对——依据：Apache Ossie 核心规范 0.3.0.dev0 https://github.com/apache/ossie/blob/main/core-spec/spec.md 顶层对象为 `datasets`、`relationships`、`metrics`（字段在 dataset 下），0.1.1 版本说明列"Core semantic model structure / datasets, relationships, fields, and metrics / Multi-dialect metric expressions"

> 度量值是查询时按筛选条件现算的统计口径（华东区上月故障率），不是某个实体自己的属性（额定功率）；它不只给 Power BI 报表用，Excel、XMLA 工具、Fabric notebook、data agent 与本体都能读。语义模型与本体的分工（"怎么算" vs "是什么"、Fabric IQ 从语义模型生成本体但不重新实现 DAX）记在 [[enterprise-ontology]]。Ossie 的来历与版本见 [[apache-ossie]]。
