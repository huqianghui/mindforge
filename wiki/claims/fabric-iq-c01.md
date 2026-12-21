---
title: "Fabric IQ 是数据不动的虚拟层，查询由 Agent 生成——ontology agent 按绑定选引擎（eventhouse 用 KQL、lakehouse 用 SQL、语义模型用 DAX、有物化图时关系遍历用 GQL），展示实际执行的查询，但它是模型在生成查询，不是确定性的编译器"
id: fabric-iq-c01
tags:
  - wiki
  - claim
---

### Claim: Fabric IQ 是数据不动的虚拟层，查询由 Agent 生成——ontology agent 按绑定选引擎（eventhouse 用 KQL、lakehouse 用 SQL、语义模型用 DAX、有物化图时关系遍历用 GQL），展示实际执行的查询，但它是模型在生成查询，不是确定性的编译器
- **ID**：fabric-iq-c01
- **关于**：[[fabric-iq]]
- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：Use the ontology agent 文档 https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent ：按绑定选 KQL / SQL / DAX / GQL，"KQL, SQL, and GQL return up to 1,000 rows by default; DAX returns up to 200"，"it never invents data"

> 本体文档原话："it isn't itself a general-purpose data-query engine"，数据"remains in the system that owns it"。agent 每次都展示查询、结果有上限、查不到就直说；Responsible AI FAQ 写明回答"might not always be correct or complete"，草稿、补丁和查询结果都要使用方自己审核——透明是它主要提供的保障。除内置 agent 外，Fabric data agent、operations agent、Foundry IQ、Copilot Studio 都能把本体当数据源，本体还能以 MCP server 开放给自建 agent，读的是同一份定义。对照 Palantir：Funnel 把数据索引进自己的对象数据库，查询和 Action 回写都走自己的引擎，多一份数据要同步，但查询正确性不依赖"翻译"这一步。
