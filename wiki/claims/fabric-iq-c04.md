---
title: "图执行是可选层、按需物化——每个本体都能生成一个只有 schema 的图结构，物化是按映射把 delta 表的行写成节点和边；要求实体设主键、只收 lakehouse 或镜像库的 delta 表，绑定语义模型、无绑定或多底表的实体进不了图，源数据变了要手动或定时刷新"
id: fabric-iq-c04
tags:
  - wiki
  - claim
---

### Claim: 图执行是可选层、按需物化——每个本体都能生成一个只有 schema 的图结构，物化是按映射把 delta 表的行写成节点和边；要求实体设主键、只收 lakehouse 或镜像库的 delta 表，绑定语义模型、无绑定或多底表的实体进不了图，源数据变了要手动或定时刷新
- **ID**：fabric-iq-c04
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
  - 官方文档｜2026-12-06｜支持｜[learn.microsoft.com/en-us/fabric/iq/ontology/how-t](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-graph)
  - 推断｜2026-12-03｜支持｜[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **复核**：2026-12-06 确认——依据：Materialize an ontology graph 文档 https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-graph ："ontology defines meaning and graph executes relationships"，"Fabric doesn't materialize it without your input"；Limitations 列出 entity type key required、only delta tables from lakehouses or mirrored databases、semantic model 绑定不支持、无绑定与多底表不可投影；物化"several minutes to several hours"；agent "uses graph only when it materially improves answer quality and explainability"
- **限定**：[[enterprise-ontology-c07]] — 本体定义语义、图执行关系的分工仍成立；图不随本体自动生成，要按需物化（对方已于 2026-12-06 按此修订，旧说法只留在原记录里，原为冲突 #15）

> 物化和数据库的物化视图是同一个思路：图结构起初像一个只有定义、没有数据的视图，物化之后 GQL 才有执行对象；要主键节点才有身份，要能从一张 delta 表读出来才谈得上搬，源数据变了图不会自己跟着变。适合依赖分析、多跳遍历、最短路径、供应链影响评估。另两个会影响 PoC 的已知问题：Fabric data agent 目前用不了绑定语义模型的本体；关系名重复会让自然语言查询出错（据文章，本次未逐条核对 troubleshooting 页）。[[enterprise-ontology]] 里 2026-08 写的"创建 Ontology 时 Graph 作为子项目自动生成"是旧版描述，enterprise-ontology-c07 已于 2026-12-06 按本条改成现行口径。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e43d17b0
- 2026-12-28 10:05｜人工（用户裁决，Claude Code 执行）｜新增关系 限定 enterprise-ontology-c07；去掉关系 反驳 enterprise-ontology-c07；引文改写｜不变｜冲突 #15 裁决（2026-12-28）：enterprise-ontology-c07 标题已改为现行结论，反驳改为限定，正文同步到最新情况｜校验 e1e29253
