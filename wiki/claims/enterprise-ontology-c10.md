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
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-03-18｜支持｜[[Palantir-Ontology的工程实践]]

> 按 2026-03 的对照：Palantir 读写统一（Action Type），AIP 深度集成，可写回操作系统，平台封闭、通过 OSDK 对外，客户偏政府、国防和大型企业；Fabric IQ 偏重为分析和 agent 提供语义，Copilot 与 agent 通过本体取上下文，写回能力较弱（Operations Agent 当时在预览），生态开放、与 Power BI 和 Notebook 集成，面向更广的企业用户。这是产品对照，Fabric IQ 的动作能力在之后的版本里可能已经变化，引用前按官方文档复核。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b5aec914
