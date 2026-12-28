---
title: "Palantir Ontology 的四类构件分语义层与动力层——Object Type、Link Type、Interface 描述\"有什么、怎么关联、有什么共性\"，Action Type 与 Function 描述\"能做什么、怎么变\"；能读也能写，是它与 BI 语义层的根本区别"
id: enterprise-ontology-c08
tags:
  - wiki
  - claim
---

### Claim: Palantir Ontology 的四类构件分语义层与动力层——Object Type、Link Type、Interface 描述"有什么、怎么关联、有什么共性"，Action Type 与 Function 描述"能做什么、怎么变"；能读也能写，是它与 BI 语义层的根本区别
- **ID**：enterprise-ontology-c08
- **关于**：[[enterprise-ontology]]、[[ontology-philosophy]]、[[semantic-layer]]
- **关于关系**：[[enterprise-ontology]] `implements` [[ontology-philosophy]]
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
  - 官方文档｜2026-12-28｜支持｜[Palantir Action types 文档](https://www.palantir.com/docs/foundry/action-types/overview/)｜An action type is the definition of a set of changes or edits to objects, property values, and links that a user can take at once. It also includes the side effect behaviors that occur with action submission
  - 官方文档｜2026-12-28｜支持｜[Palantir Interfaces 文档](https://www.palantir.com/docs/foundry/interfaces/interface-overview/)｜An interface is an Ontology type that describes the shape of an object type and its capabilities；可被多个 object type 实现、可继承；由 interface properties、link type constraints、action type constraints 组成。"与 BI 语义层的根本区别"是作者判断，文档未直接对比
- **复核**：2026-12-28 确认——依据：[Palantir Action types 文档](https://www.palantir.com/docs/foundry/action-types/overview/)、[Palantir Interfaces 文档](https://www.palantir.com/docs/foundry/interfaces/interface-overview/)

> Object Type 背后对应一个或多个数据集，要定主键、从数据列映射属性（含共享属性、派生属性、结构体）、设细粒度安全控制；Link Type 让本体成为图而不是扁平表，用户能沿关系链导航；Interface 做多态，多个类型共享同一形状时统一描述。Action Type 是写端：参数与校验、提交条件、副作用（通知、Webhook）、由 Function 支撑的批量逻辑，把每一个运营动作（调阀门、批工单、调库存）建模、关联、治理；Function 用 TypeScript 或 Python 写任意复杂的业务逻辑。传统架构里表和视图面向存储、ETL 管道随需求丛生、API 点对点集成 N(N-1)/2、数据湖解决存储没解决语义、BI 语义层只读不写；本体作为单一逻辑层，新应用只需引用已有的对象与动作类型，权限跟着对象走而不是在每个应用里重做。这几类构件和哲学本体论的问题一一对应：有什么存在（Object Type）、之间什么关系（Link Type）、有什么属性（Property）、能对它做什么（Action Type）、怎么变化（Function）、有什么共性（Interface），对照 [[ontology-philosophy]] 的五组范畴映射，Palantir 多出来的正是"动作"这一组。


> 2026-12-28 复核补充：官方文档里 interface 现在除了共享属性，还能带 link type 与 action type 约束，"有什么共性"也扩到了"能做什么"。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a08f60ae
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→enterprise-ontology `implements` ontolo…｜不变｜补「关于关系」：这条 Claim 说明了 enterprise-ontology implements ontology-philosophy｜校验 1b8d2aa8
- 2026-12-28 15:09｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Palantir Action type…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方文档支持 action type 是写端（编辑 + 副作用）、interface 描述共享形状；interface 现在还能约束 link 与 action｜校验 bbba8b37
