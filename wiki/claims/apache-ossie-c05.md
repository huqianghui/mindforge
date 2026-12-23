---
title: "转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Auto Ontology 双向且往返保留 ID、SQL 和原生元数据；Power BI / Fabric 语义模型双向、离线、输出 TMSL / TMDL / PBIP；Palantir 只有本体导出 → Ossie 一个方向；OWL 双向但经 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射（数据集、连接路径、指标）、没有 `rdfs:domain` 的属性也会被丢；SHACL 只从 Ossie 生成，每个实体类型变成一个 `sh:NodeShape`，多重性与 `requires` 变成属性形状上的计数"
id: apache-ossie-c05
tags:
  - wiki
  - claim
---

### Claim: 转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Auto Ontology 双向且往返保留 ID、SQL 和原生元数据；Power BI / Fabric 语义模型双向、离线、输出 TMSL / TMDL / PBIP；Palantir 只有本体导出 → Ossie 一个方向；OWL 双向但经 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射（数据集、连接路径、指标）、没有 `rdfs:domain` 的属性也会被丢；SHACL 只从 Ossie 生成，每个实体类型变成一个 `sh:NodeShape`，多重性与 `requires` 变成属性形状上的计数
- **ID**：apache-ossie-c05
- **关于**：[[apache-ossie]]、[[semantic-layer]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
- **复核**：2026-12-16 核对——依据：ossie-converters 仓库顶层 40 余个目录（dbt、cube、snowflake、databricks、tableau、microsoft、nvidia、palantir、linkml、owl、rdfs、shacl、salesforce、thoughtspot 等）；owl/README："Both directions go through LinkML … `derived_by` rules and `ontology_mappings` (datasets, join paths, metrics) are dropped … A property with no `rdfs:domain` is dropped"；shacl/README："Each entity type becomes a `sh:NodeShape` … property shape with counts and range derived from the multiplicity, `requires`, and the role's concept"；palantir/README 只有 `palantir_to_ossie` 一个模块；nvidia/README："Auto Ontology → Ossie → Auto Ontology round trip"，导入时把原生文档整个嵌进 `NVIDIA_AUTO_ONTOLOGY` 扩展以保住往返；microsoft/README："Power BI output is available as a TMSL model.bim mapping, a TMDL document, or the split TMDL semantic model folder of a Power BI project (PBIP). The conversion is offline"

> 看方向和损失，比看"支持列表"更能说明一件事能不能接：OWL 方向丢的正是 Ossie 独有的推导规则和映射层，所以 Ossie → OWL 只能把 O 层带过去；SHACL 只出不进，是把 Ossie 的声明翻成封闭世界校验。各层之间的转换不对称，是因为三种表达本来就不在同一层（见 [[enterprise-ontology]] "同叫约束、执行者不同"一条）。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 开源项目文档（时效性强）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6413c63e
