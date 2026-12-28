---
title: "Palantir 与 Fabric IQ 都用本体，但定位不同——前者是企业操作系统的核心抽象、读写统一，后者是数据平台的语义统一层、偏重读端"
id: enterprise-ontology-c10
tags:
  - wiki
  - claim
---

### Claim: Palantir 与 Fabric IQ 都用本体，但定位不同——前者是企业操作系统的核心抽象、读写统一，后者是数据平台的语义统一层、偏重读端
- **ID**：enterprise-ontology-c10
- **关于**：[[enterprise-ontology]]、[[fabric-iq]]
- **关于关系**：[[fabric-iq]] `implements` [[enterprise-ontology]]
- **来源**：[[Palantir-Ontology的工程实践]]
- **首次出现**：2026-03-18
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-03-18｜支持｜[[Palantir-Ontology的工程实践]]
  - 官方文档｜2026-12-28｜支持｜[Fabric 本体 Operations agent 文档](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-create-operations-agent)｜Operations agent 仍标 This feature is in preview；recommend actions，经 Activator / Power Automate 触发外部流程
  - 官方文档｜2026-12-28｜支持｜[Fabric 本体业务规则文档](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules)｜A business rule is a natural-language definition. Ontology doesn't run the rule against data or execute actions；The ontology new experience doesn't provide Activator integration
  - 官方文档｜2026-12-28｜支持｜[Fabric 本体总览](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)｜Ontology (preview)；定位为给人、应用与 agent 的共享业务语言与上下文
- **复核**：2026-12-28 修订——依据：Fabric 本体业务规则文档与 Operations agent 文档的 12-28 复核依据

> 按 2026-03 的对照：Palantir 读写统一（Action Type），AIP 深度集成，可写回操作系统，平台封闭、通过 OSDK 对外，客户偏政府、国防和大型企业；Fabric IQ 偏重为分析和 agent 提供语义，Copilot 与 agent 通过本体取上下文，写回能力较弱（2026-12-28 复核：本体与 Operations agent 都还在预览；Operations agent 能推荐动作、经 Activator / Power Automate 触发外部流程，但这是 agent 自己的通道，新版本体体验本身没有接 Activator；业务规则平台不执行），生态开放、与 Power BI 和 Notebook 集成，面向更广的企业用户。这是产品对照，Fabric IQ 的动作能力在之后的版本里可能已经变化，引用前按官方文档复核。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b5aec914
- 2026-12-28 15:09｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Fabric 本体 Operations…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Fabric 本体与 Operations agent 到 12-28 仍是预览；业务规则平台不执行，新版本体体验没有接 Activator，写回仍弱｜校验 8440129f
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜复核 2026-12-28 修订——依据：[Fabric 本体 Operations…→2026-12-28 修订——依据：Fabric 本体业务规则文档与 Oper…；引文改写｜不变｜修订：冲突 #8：拆开一句里的两种说法，写明 Activator 与新版本体无集成｜校验 f4a05b67
