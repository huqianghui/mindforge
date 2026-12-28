---
title: "转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Auto Ontology 双向，NVIDIA 往返保留 ID、SQL 和原生元数据，Cube 把无对应字段的原生特性存进扩展字段，dbt 不承诺无损；Power BI / Fabric 语义模型双向、离线、输出 TMSL / TMDL / PBIP；Palantir 只有本体导出 → Ossie 一个方向；OWL 双向但经 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射（数据集、连接路径、指标）；SHACL 只从 Ossie 生成，每个实体类型变成一个 `sh:NodeShape`，多重性与 `requires` 变成属性形状上的计数"
id: apache-ossie-c05
tags:
  - wiki
  - claim
---

### Claim: 转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Auto Ontology 双向，NVIDIA 往返保留 ID、SQL 和原生元数据，Cube 把无对应字段的原生特性存进扩展字段，dbt 不承诺无损；Power BI / Fabric 语义模型双向、离线、输出 TMSL / TMDL / PBIP；Palantir 只有本体导出 → Ossie 一个方向；OWL 双向但经 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射（数据集、连接路径、指标）；SHACL 只从 Ossie 生成，每个实体类型变成一个 `sh:NodeShape`，多重性与 `requires` 变成属性形状上的计数
- **ID**：apache-ossie-c05
- **关于**：[[apache-ossie]]、[[semantic-layer]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
  - 官方文档｜2026-12-28｜支持｜[ossie-converters owl README](https://github.com/apache/ossie-converters/blob/main/owl/README.md)｜经 LinkML 双向；Ossie → OWL 丢 derived_by 与 ontology_mappings
  - 官方文档｜2026-12-28｜支持｜[ossie-converters shacl README](https://github.com/apache/ossie-converters/blob/main/shacl/README.md)｜只有 ossie_to_shacl；实体类型变 sh:NodeShape
  - 官方文档｜2026-12-28｜限定｜[ossie-converters owl README](https://github.com/apache/ossie-converters/blob/main/owl/README.md)｜无 rdfs:domain 的属性在 OWL → Ossie 时归入额外的 Thing 实体类型，不再丢弃
  - 官方文档｜2026-12-28｜限定｜[ossie-converters dbt README](https://github.com/apache/ossie-converters/blob/main/dbt/README.md)｜dbt 转换双向，但不承诺无损
- **复核**：2026-12-28 修订——依据：[ossie-converters owl README](https://github.com/apache/ossie-converters/blob/main/owl/README.md)、[ossie-converters shacl README](https://github.com/apache/ossie-converters/blob/main/shacl/README.md)、[ossie-converters dbt README](https://github.com/apache/ossie-converters/blob/main/dbt/README.md)

> **原论断**：转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Auto Ontology 双向且往返保留 ID、SQL 和原生元数据；Power BI / Fabric 语义模型双向、离线、输出 TMSL / TMDL / PBIP；Palantir 只有本体导出 → Ossie 一个方向；OWL 双向但经 LinkML 中转，Ossie → OWL 会丢掉 `derived_by` 推导规则和本体映射（数据集、连接路径、指标）、没有 `rdfs:domain` 的属性也会被丢；SHACL 只从 Ossie 生成，每个实体类型变成一个 `sh:NodeShape`，多重性与 `requires` 变成属性形状上的计数
>
> **修订说明（2026-12-28 修订）**：原标题有两处与现行 ossie-converters README 不符："没有 rdfs:domain 的属性也会被丢"在 12-18 的提交后改为归入额外的 Thing 实体，且属于 OWL → Ossie 方向；"dbt MetricFlow、Cube、NVIDIA 往返保留 ID、SQL 和原生元数据"只对 NVIDIA 成立，Cube 把无对应字段的原生特性存进扩展字段，dbt 不承诺无损。整体不对称版图不变。
>
> 以下为原记录：
>
> 看方向和损失，比看"支持列表"更能说明一件事能不能接：OWL 方向丢的正是 Ossie 独有的推导规则和映射层，所以 Ossie → OWL 只能把 O 层带过去；SHACL 只出不进，是把 Ossie 的声明翻成封闭世界校验。各层之间的转换不对称，是因为三种表达本来就不在同一层（见 [[enterprise-ontology]] "同叫约束、执行者不同"一条）。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 开源项目文档（时效性强）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6413c63e
- 2026-12-28 16:40｜/revalidate｜论断 转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Au…→也可更新标题）转换器版图不对称——dbt MetricFlow、Cube、NV…；最近更新 2026-12-16→2026-12-28；复核 2026-12-16 核对——依据：ossie-converters 仓库顶层…→2026-12-28 修订——依据：[ossie-converters owl…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：整体不对称版图（Palantir 单向、SHACL 只出、OWL 经 LinkML 双向并丢 derived_by/映射、Power BI 离线 TMSL/TMDL/PBIP、NVIDIA 往返保真）在 ossie-converters 当前 README 仍成立；但"没有 rdfs:domain 的属性被丢"已不对（现在归到额外的 Thing 实体类型，且属于 OWL → Ossie 方向），"dbt 往返保留"README 明说不保证无损。｜校验 bff87690
- 2026-12-28 16:40｜/revalidate｜论断 也可更新标题）转换器版图不对称——dbt MetricFlow、Cube、NV…→转换器版图不对称——dbt MetricFlow、Cube、NVIDIA Au…｜不变｜修正：新标题开头误带了提案里的括号残片｜校验 b2f69fd8
