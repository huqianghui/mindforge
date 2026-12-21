---
title: "Fabric IQ Graph 是真正的 LPG 图数据库引擎——Ontology 做语义路由层、Graph 做计算层"
id: enterprise-ontology-c07
tags:
  - wiki
  - claim
---

### Claim: Fabric IQ Graph 是真正的 LPG 图数据库引擎——Ontology 做语义路由层、Graph 做计算层
- **ID**：enterprise-ontology-c07
- **关于**：[[enterprise-ontology]]、[[fabric-iq]]
- **关于关系**：[[fabric-iq]] `implements` [[enterprise-ontology]]
- **来源**：[[Microsoft-Fabric-IQ与本体论]]
- **首次出现**：2026-07-24
- **最近更新**：2026-12-06
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Fabric graph 文档 https://learn.microsoft.com/en-us/fabric/graph/overview ：labeled property graph，用 ISO GQL；Fabric IQ overview https://learn.microsoft.com/en-us/fabric/iq/overview ：Ontology 创建后可选生成内置 graph model。路由到 Semantic Model 的细节与 'scale-out' 措辞本轮未逐句核对；2026-12-06 修订——依据：Materialize an ontology graph 文档 https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-graph ："The graph isn't required, and Fabric doesn't materialize it without your input"

> **现行结论（2026-12-06 修订）**：LPG、GQL、"本体定义含义、图执行关系"的分工仍成立；"创建 Ontology 时 Graph 作为子项目自动生成"是旧版描述——新版每个本体只自动有一个 schema 图，实例数据要自己选范围物化，要求主键、只收 delta 表、绑定语义模型的实体进不了图；路由由 ontology agent 按绑定选 KQL / SQL / DAX / GQL，只在显著提升答案时走图。详见 [[fabric-iq]]。
>
> 以下为原记录：
> Fabric IQ 的 Graph 与 Microsoft Graph（`graph.microsoft.com`，M365 REST API 网关）完全无关：它是原生 scale-out 图数据库引擎，实现 **Labeled Property Graph（LPG）**模型，查询语言用 ISO 标准 **GQL**（而非 Cypher/GraphQL）。与 Ontology 的分工是"语义层 + 计算层"：Ontology 作为语义路由层，把聚合类查询（KPI/DAX）路由到 Semantic Model、把多跳遍历和图算法路由到 Graph Engine。转换逻辑：关系表每行 → 节点，外键 → 带属性的边；创建 Ontology 时 Graph 作为子项目自动生成。价值边界清晰：单跳查询等价 SQL JOIN 不需要图，3 层以上关系穿越（"订单→发货→温度传感器→冷链违规"）才是 Graph 的主场。当前限制：不随上游自动刷新（需手动/定时）、不支持 Schema 演化（结构变更要重新 ingest）。
