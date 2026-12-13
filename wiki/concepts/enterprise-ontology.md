---
title: "Enterprise Ontology"
created: "2026-04-13"
updated: "2026-12-11"
tags:
  - wiki
  - concept
  - ontology
  - data-platform
  - fabric-iq
  - palantir
  - semantic-layer
aliases:
  - "企业本体论"
  - "Enterprise Ontology"
  - "Palantir Ontology"
related:
  - "[[ontology-philosophy]]"
  - "[[rag-architecture-comparison]]"
  - "[[fabric-iq]]"
  - "[[graphrag]]"
  - "[[ontology-coverage-testing]]"
  - "[[pike-rag]]"
---

# Enterprise Ontology

## 摘要

企业数据在数据湖中实现了物理统一，但语义仍然碎片化——不同团队对"客户"、"订单"、"产品"的解释不一致。Ontology 作为统一语义定义层，让所有下游工具（Power BI、Notebook、AI Agent）共享同一套业务词汇。Microsoft Fabric IQ 是微软首次在数据平台产品中正式采用"Ontology"一词。Palantir Ontology 则是从静态数据地图升级为实时导航系统，具有 Action Types 的行动闭环能力。

落到存储上，本体的关系就是外键和关联表，和第三范式没有本质区别；差别在意思写在哪——本体按业务含义组织、意思更严，松开的是和物理存储的绑定，是一层与存储解耦的语义层。本体自己通常不是查询引擎：实体、属性、固定步数的关系能确定性地翻译成 SQL，传递和多跳要靠递归或图，约束只能校验，自然语言规则交给模型（OWL 2 QL 为"一定能改写成 SQL"主动砍掉了传递、函数性、关系链和同一实体声明）。Fabric IQ 的新版细节见 [[fabric-iq]]，覆盖程度怎么测见 [[ontology-coverage-testing]]，与 GraphRAG 的关系见 [[graphrag]]。

## Claims

### Claim: 企业数据物理统一但语义碎片化

- **来源**：[[Microsoft-Fabric-IQ与本体论]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 语义碎片化、Fabric IQ、ontology：wiki/concepts/enterprise-ontology.md）

> 不同团队对"客户"、"订单"、"产品"的解释不一致，导致报表错位和 AI 回答不准确。

### Claim: Fabric IQ 是微软首次正式采用"Ontology"

- **来源**：[[Microsoft-Fabric-IQ与本体论]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Fabric IQ 文档 https://learn.microsoft.com/en-us/fabric/iq/overview 显示 Ontology 为 Fabric IQ 的核心 item，但仍标注 (preview)；'首次'一词本轮无官方佐证

> **现行结论（2026-11-07 修订）**：Fabric IQ 及 Ontology 目前仍为 preview（预览），并去掉或弱化'首次'的断言
>
> 以下为原记录：
> 首次在数据平台产品中正式使用该术语。

### Claim: Ontology 将数据从"可查询"升级为"可理解、可推理、可行动"

- **来源**：[[Fabric-IQ本体管理实操]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-06
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 enterprise-ontology、Fabric IQ、Palantir）；2026-12-06 修订——依据：Fabric IQ 新版 Define business rules 文档 https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules ："Ontology doesn't run the rule against data or execute actions"

> **现行结论（2026-12-06 修订）**："可理解"成立；"可推理、可行动"在 Fabric IQ 新版里不由本体本身提供——规则只存不执行、不执行动作，推理靠读到规则的 agent，行动要另配 operations agent 或 Activator。Palantir 的 Action Type 才是本体自带的"可行动"。详见 [[fabric-iq]]。
>
> 以下为原记录：
> 超越传统数据仓库的真正价值主张。

### Claim: Palantir Ontology 是操作语义层而非数据库

- **来源**：[[Palantir-Ontology的工程实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Palantir 文档 https://palantir.com/docs/foundry/ontology/overview 称 Ontology 是 operational layer 并含 semantic 与 kinetic 两类要素；https://palantir.com/docs/foundry/object-backend/overview 另有 Object databases 为对象建索引

> **现行结论（2026-11-07 修订）**：'不复制数据'过于绝对：Ontology 通过 backing datasource 映射，运行时由 object databases 索引对象数据；应改为'语义+动作的操作层，而非单纯数据库'
>
> 以下为原记录：
> 不复制数据，而是编码业务逻辑。将企业数据景观从"静态地图"升级为"实时导航系统"。

### Claim: DDD 是"蓝图思维"，Palantir Ontology 超越纯数据建模

- **来源**：[[Palantir数据本体论：从概念到产品]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Palantir Action Types 文档 https://palantir.com/docs/foundry/action-types/overview ：action 是修改对象/属性/链接的事务，逻辑与校验跨应用一致；Ontology 含 kinetic 要素

> DDD 告诉你如何建模，Ontology 提供运行时平台——通过 Action Types 实现行动闭环。

### Claim: Ontology 为 AI/ML 模型提供结构化语义基础

- **来源**：[[Palantir数据本体论：从概念到产品]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-15
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 enterprise-ontology、Ontology 语义基础、AI/ML）

> 让模型在语义明确的对象图上推理而非原始数据表，降低幻觉风险。

### Claim: Fabric IQ Graph 是真正的 LPG 图数据库引擎——Ontology 做语义路由层、Graph 做计算层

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

### Claim: Palantir Ontology 的四类构件分语义层与动力层——Object Type、Link Type、Interface 描述"有什么、怎么关联、有什么共性"，Action Type 与 Function 描述"能做什么、怎么变"；能读也能写，是它与 BI 语义层的根本区别

- **来源**：[[Palantir-Ontology的工程实践]]
- **首次出现**：2026-03-18
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> Object Type 背后对应一个或多个数据集，要定主键、从数据列映射属性（含共享属性、派生属性、结构体）、设细粒度安全控制；Link Type 让本体成为图而不是扁平表，用户能沿关系链导航；Interface 做多态，多个类型共享同一形状时统一描述。Action Type 是写端：参数与校验、提交条件、副作用（通知、Webhook）、由 Function 支撑的批量逻辑，把每一个运营动作（调阀门、批工单、调库存）建模、关联、治理；Function 用 TypeScript 或 Python 写任意复杂的业务逻辑。传统架构里表和视图面向存储、ETL 管道随需求丛生、API 点对点集成 N(N-1)/2、数据湖解决存储没解决语义、BI 语义层只读不写；本体作为单一逻辑层，新应用只需引用已有的对象与动作类型，权限跟着对象走而不是在每个应用里重做。这几类构件和哲学本体论的问题一一对应：有什么存在（Object Type）、之间什么关系（Link Type）、有什么属性（Property）、能对它做什么（Action Type）、怎么变化（Function）、有什么共性（Interface），对照 [[ontology-philosophy]] 的五组范畴映射，Palantir 多出来的正是"动作"这一组。

### Claim: 本体在 AI 平台里承担三件事——把 LLM 的回答锚定在定义好的实体与关系上、把已有业务流程变成 AI 可调用的工具、把 AI 决策带着人工审核与审计写回业务系统

- **来源**：[[Palantir-Ontology的工程实践]]
- **首次出现**：2026-03-18
- **最近更新**：2026-11-24
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务

> Palantir AIP 的主张是把 LLM 锚定在企业本体上。三重角色：① 数据锚定，回答基于本体里的实体、属性和关系而不是自由联想，减少幻觉；② 逻辑绑定，已有的业务流程、机器学习模型、优化工具成为 AI 能调用的工具，比如分析供应链风险时直接调用已定义的"重新平衡库存"动作，不用另开接口；③ 动作同步，把决策写回 ERP、排程平台或边缘设备，内置人工审核和完整审计。配套能力是执行前的情景分析、限定边界内的受限自动化、人和 AI 活动的完整记录。这和 agent 平台里"边界内自主 + 审批 + 追溯"是同一套要求，区别是边界由本体里的动作类型定义。

### Claim: Palantir 与 Fabric IQ 都用本体，但定位不同——前者是企业操作系统的核心抽象、读写统一，后者是数据平台的语义统一层、偏重读端

- **来源**：[[Palantir-Ontology的工程实践]]
- **首次出现**：2026-03-18
- **最近更新**：2026-11-24
- **置信度**：0.5
- **状态**：active
- **证据类型**：产品与服务

> 按 2026-03 的对照：Palantir 读写统一（Action Type），AIP 深度集成，可写回操作系统，平台封闭、通过 OSDK 对外，客户偏政府、国防和大型企业；Fabric IQ 偏重为分析和 agent 提供语义，Copilot 与 agent 通过本体取上下文，写回能力较弱（Operations Agent 当时在预览），生态开放、与 Power BI 和 Notebook 集成，面向更广的企业用户。这是产品对照，Fabric IQ 的动作能力在之后的版本里可能已经变化，引用前按官方文档复核。

### Claim: 本体、DDD、Data Mesh 回答的是三个不同问题——DDD 教你怎么正确描述一个领域，Data Mesh 决定谁拥有数据、谁对质量负责，本体管数据如何被理解和操作；三者互补而不是替代

- **来源**：[[Palantir数据本体论：从概念到产品]]
- **首次出现**：2026-03-18
- **最近更新**：2026-11-24
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> DDD 是方法论、聚焦领域模型、没有行动能力、要工程团队自己实现，产出是领域模型文档和代码结构；Data Mesh 是去中心化架构，领域团队各自拥有数据产品、联邦治理、领域自治，适合大型分布式组织；Palantir 本体是集中式语义层加操作闭环、统一模型、对象级权限的集中治理，适合需要全局视图和统一决策的组织。一句话类比：DDD 是设计图纸的思想，Data Mesh 是团队分工与治理的组织架构，本体是把"数据 → 语义 → 决策 → 行动"全链路放在一个平台上的集中式引擎。上面"DDD 是蓝图思维"一条只比了前两者。

### Claim: 从数据到业务的落地是三步——把表重塑成对象与链接、让全组织对同一个对象说同一种语言、定义可执行的操作形成"决策再录入"的闭环；统一语言靠数据、逻辑、操作三层的活模型，而不是一份数据字典

- **来源**：[[Palantir数据本体论：从概念到产品]]
- **首次出现**：2026-03-18
- **最近更新**：2026-11-24
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> 第一步把 `tbl_customer`、`tbl_order` 这类表和 JOIN 换成 Customer、Order 对象和它们之间的语义关系，产出一张数据地图；第二步让销售、财务、客服说的"客户"指向同一个对象、同一套属性和关系——数据字典只是名词解释，本体还定义了关系、当前状态和行为模式，是数字孪生；第三步通过动作类型让人和 AI 能直接执行操作（调库存、批工单、重新分配资源），结果实时写回本体，形成"决策 → 执行 → 数据更新 → 新分析 → 新决策"的闭环。统一语言的实现依赖三层：数据层整合清洗并映射为对象，逻辑层定义规则与计算，操作层连回业务系统。逻辑层再按粒度分三档：定义层面的小模型（订单金额 = 单价 × 数量）、关系层面的中模型（供应商评级低于阈值时关联采购单要额外审批）、分析判断层面的大模型（按历史预测需求波动、自动调安全库存）。

### Claim: 本体不是买来就能用的产品，而是要深度实施的方案——派驻前线部署工程师手工梳理每个对象类型和关系，AI 能辅助但业务理解靠人；全组织共享后还要解决变更冲突、版本发布与权限隔离

- **来源**：[[Palantir数据本体论：从概念到产品]]
- **首次出现**：2026-03-18
- **最近更新**：2026-11-24
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务

> 把一个组织的业务完整映射成本体是极其复杂的工程。Palantir 的做法是向客户派驻 FDE，深入业务流程、手工建模；AIP 推出后部分建模可以由 AI 辅助，但核心的业务理解和决策仍依赖人类专家——这种重度定制化本身就是它的壁垒之一。本体被全组织共享以后的挑战是灵活性与版本冲突，对应手段是 AI 实时监测本体变更并预警冲突、自研的部署与版本管理平台（版本控制、灰度、回滚）、军工级的权限与密级隔离。这一条和 [[forward-deployed-engineer]] 的"FDE 是外部调节器"互相印证：本体越深，越需要持续的人在客户现场调节。

### Claim: 存储这一层，本体的关系和第三范式没有本质区别——Palantir 的 link type 一对一、一对多用外键支撑，多对多用 join table 数据集；Fabric IQ 建关系时可指定一张 mapping table，不指定就用两边实体表的列直接连

- **来源**：[[Ontology系列01：本体不只是外键]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务

> Palantir 文档打的比方：link type 的定义"相当于两个数据集之间的 join"，一条 link"相当于 join 之后的一行"。Fabric IQ 的"Use mapping table"开关例子是用 `dimproducts` 的 `ProductId` 与 `SupplierId` 定义"产品由谁供货"。本体没有发明一种新的方式来存关系。

### Claim: 本体和第三范式的差别在"意思写在哪里"——本体在意思上更严（类有定义和层级，关系有名字、定义、方向和约束），真正松开的是和物理存储的绑定；本体是一层按业务含义组织、与存储解耦、映射回底层数据、让下游共用一套理解的语义层

- **来源**：[[Ontology系列01：本体不只是外键]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论

> 第三范式为不冗余把"设备"拆进 `equipment` 与 `equipment_spec`，`part_equipment` 到底是"组成""兼容"还是"备件清单"，表结构里看不出来；本体里"变压器是一种设备"继承设备的属性，"部件 —组成→ 设备"两端类型写清，"一台设备最多安装于一个变电站"是约束，再绑回原来两张表。这修正了"本体是比第三范式更松散的结构"的说法：存储怎么拆表不影响本体怎么建模，本体改了也不用动表。它沉淀的是理解，不一定是数据——Fabric IQ 绑定数据"without requiring the ontology to become a separate data store"，Palantir 则把数据索引进自己的对象存储。

### Claim: 关系要分两层维护——定义层由领域专家像代码一样评审、版本化，变化慢；实例层大多自动产生，来源有四种：从结构化数据映射、从文档抽取、由规则推出、专家手工补

- **来源**：[[Ontology系列01：本体不只是外键]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> 用 Palantir 的说法，link type 是关系的 schema，link 是它的一个实例。企业场景里从外键或关联表映射的实例占比最大，数据库一更新关系就跟着更新；从文档抽取的就是 GraphRAG、PIKE-RAG 在做的事，结果会错、需要校验；规则推出的（螺栓组成泵、泵组成机组 → 螺栓属于机组）能否落到数据库上执行受 OWL 2 QL 边界约束；专家手补的是数据和文档里都没有的经验关系。客户的难点是第二种没有受定义层约束——抽出来的关系既对不上专家的定义，也和映射出来的关系连不起来（见 [[graphrag]]）。Fabric IQ 在定义层提供命名版本、回滚和"agent 只出提案、人确认后写入、补丁保留稳定 ID"（见 [[fabric-iq]]）。

### Claim: 统一 ID 是本体的前提，不是本体的产物——把 ERP 的客户和 CRM 的客户认成同一个是主数据管理和实体解析的工作，没有本体也能做；本体需要它并给它一个明确位置

- **来源**：[[Ontology系列01：本体不只是外键]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论

> Palantir 每个对象类型都有主键；Fabric IQ 新版允许实体类型不设主键，但这样的实体进不了物化图。ID 没统一，本体和 GraphRAG 两边的实体都对不上。OWL 2 QL 也把"同一实体声明"排除在外，交给事先处理（见下面执行路线一条）。

### Claim: 加一种关系的物理成本两边差不多，真正的差别是改完以后下游能不能共用同一套定义；数据早就在、只差一次声明时，本体确实更省事

- **来源**：[[Ontology系列01：本体不只是外键]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论

> 数据库加一张关联表或一列代价不大；底层数据本来没有时两边都得先把数据造出来。只改数据库，新表的意思只有建表的人知道，报表、API、Notebook、Agent 各自理解、各自写 join；在本体里定义一次（名字、含义、绑定哪张表），所有下游通过同一层看到它。Fabric IQ 文档把这作为本体的出发点："Instead of requiring every consumer to interpret tables, columns, measures, and joins independently, an ontology supplies reusable business concepts and source mappings across domains."

### Claim: OWL 的语义是模型论的、默认开放世界——本体是一组约束，所有满足约束的"世界"都是它的模型，推理结论是在每个模型里都成立的事；没写的算"未知"，和数据库"查不到就是没有"的封闭世界相反

- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]
- **首次出现**：2026-12-05
- **最近更新**：2026-12-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **漂移复核**：2026-12-13 确认——来源文章 12-11 只补了 OWL 命名与译名两段、把"描述本体的标准语言"改为"写本体的标准语言"，本条内容不受影响

> OWL 是 W3C 推荐标准，基础是描述逻辑，一份本体由公理组成：有哪些类、谁是谁的子类、有哪些关系、两端是什么类、某关系最多几个值。把它理解成"划定了一个解空间"是对的。缩写由来：2001 年底 WebOnt 工作组本已大体定名 WOL，Tim Finin 在邮件列表提议改 OWL（信里写的是"Ontology Web Language"），理由是读法唯一、好做 logo、猫头鹰象征智慧，并提到 Bill Martin 1970 年代的知识表示项目 OWL（One World Language）；"借《小熊维尼》里把名字拼成 WOL 的猫头鹰"在原始邮件里没有，是后来附会的。

### Claim: OWL 是用来定义、表达本体的语言，本体是用它写出来的产物——中文应译"Web 本体语言"，不译"本体描述语言"

- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]、[[Microsoft-Fabric-IQ与本体论]]（DTDL 是模型定义语言，12-11 同批改正）
- **首次出现**：2026-12-11
- **最近更新**：2026-12-11
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-12-11 确认——依据：W3C OWL Overview 第 1 节 https://www.w3.org/TR/owl-features/ ："OWL can be used to explicitly represent the meaning of terms in vocabularies and the relationships between those terms. This representation of terms and their interrelationships is called an ontology."；经 W3C Translations 发布的中文译本均作"OWL Web 本体语言"（如 https://www.lib.szu.edu.cn/nkos/OWL2/OWL2OverviewSimplifiedChinese.htm ）

> 用 OWL 把术语的含义和关系表示出来，表示出来的那份东西才叫本体：OWL 与本体的关系，相当于 SQL DDL 与它建出来的 schema、Java 与用它写的程序。"本体描述语言"把语言说成在描述一个已存在的本体，层次弄反了；而且"描述"在语义网里已有固定所指——RDF 是资源描述框架（Resource Description Framework），OWL 的形式基础是描述逻辑（Description Logic），再叫"描述语言"会让一个词在三个层次各指一物。英文名本身也不含 Description：正式名称是 Web Ontology Language，缩写 OWL 来自 Finin 的提议（见上一条），不是从用途逐词推出来的。同理，DTDL 是 Digital Twins Definition Language，也是"定义语言"。

### Claim: OWL 2 QL 为保证"一定能改写成 SQL"主动去掉了传递关系、函数性关系、关系链和同一实体声明等能力——本体能表达的比单条 SQL 多，是规范刻意砍掉这些才换来可翻译

- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-13
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-12-06 确认——依据：W3C OWL 2 Profiles 第 3 节 https://www.w3.org/TR/owl2-profiles/ ：不支持 TransitiveObjectProperty、Functional / InverseFunctional 属性、property chains、SameIndividual（还有基数限制、HasKey、并集等）；加入同一实体断言会让查询"no longer first order rewritable"；查询可"rewriting the query into an SQL query that is then answered by the RDBMS system"
- **漂移复核**：2026-12-13 确认——来源文章 12-11 只补了 OWL 命名与译名两段、把"描述本体的标准语言"改为"写本体的标准语言"，本条内容不受影响

> 传递关系和关系链容易混：传递是同一条关系接自己（组成 ∘ 组成 ⊑ 组成），步数不固定；关系链是几条不同关系按固定顺序接起来得到另一条关系（安装于 ∘ 属于 ⊑ 位于），传递是链的特例。难处不同——固定长度的链本身只是几次 JOIN，麻烦在它能和别的公理叠加、递归展开；传递从一开始就要求不定步数，单条非递归 SQL 写不出来。

### Claim: 本体里的东西按执行方式分五条路——实体、属性和固定步数的关系翻译成源系统查询（OBDA，如 Ontop 把 SPARQL 改写成 SQL）；传递与不定步数路径走递归 SQL 或图引擎；约束只能写成校验查询（如 SHACL）、不能据此推理；同一实体交给主数据管理事先做掉；自然语言规则交给模型

- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论
- **漂移复核**：2026-12-13 确认——来源文章 12-11 只补了 OWL 命名与译名两段、把"描述本体的标准语言"改为"写本体的标准语言"，本条内容不受影响

> 子类理论上也能翻译：查父类时把各子类的表 UNION 起来，但 Fabric IQ 目前不做（不支持多态查询）。`WITH RECURSIVE` 不是所有引擎都支持，数据一大就慢，Fabric IQ 把多跳、可达性、最短路径交给可选的图执行层。Fabric IQ 的业务规则是自然语言，根本不会被翻译成 SQL，执行对不对取决于模型；指标来自 Power BI 语义模型的 DAX 度量值，由语义模型计算，也不是 SQL。按这五条路逐元素标注，就是 [[ontology-coverage-testing]] 的第一步。

### Claim: 语义模型回答"怎么算"，本体回答"是什么"——度量值是查询时按筛选条件现算的统计口径，不是实体属性；Fabric IQ 能从语义模型生成本体，但不重新实现 DAX，度量值挂到实体上成为指标

- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]
- **首次出现**：2026-12-05
- **最近更新**：2026-12-13
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **漂移复核**：2026-12-13 确认——来源文章 12-11 只补了 OWL 命名与译名两段、把"描述本体的标准语言"改为"写本体的标准语言"，本条内容不受影响

> 在微软语境里，语义模型指 Power BI / Fabric 的一类项目（2023 年 11 月前叫数据集，改名不改对象，底层是 Analysis Services 表格模型）：事实表、维度表、表间关系，加一组为报表服务的计算。它不只给 Power BI 报表用，Excel、XMLA 工具、Fabric notebook、data agent 与本体都能读；离开微软语境，"语义模型 / 语义层"是更宽的概念（dbt Semantic Layer、Cube、LookML 同类）。DAX 是写这些计算的公式语言（2009 年随 PowerPivot 推出，部分从 MDX 演化而来；DAX 而非 DAE 的缩写理由微软无正式说法，文中是推测）。属性是某台设备自己的值（额定功率），度量值是对一批设备算出的口径（华东区上月故障率）。文档原话"the source semantic model remains the owner of the DAX expression"，本体只记这个指标挂在哪个实体上、业务含义是什么，好让 agent 用组织定好的口径而不是自己再算。把知识库也建成本体时：概念、文章、Claim 是实体放 lakehouse 绑定，计数类做成度量值挂上去——但绑定语义模型的实体进不了物化图，简单计数 agent 生成聚合 SQL 也能答，做成度量值的意义在于口径固定。

### Claim: LLM 抽取的知识"对不对"可拆成五层——有据、忠实、合规、完整、真实；开放抽取天然能做到有据、可抽样测忠实，合规与完整没有本体就无从判断，真实只有数据和业务的负责人能回答——本体先要做的是让"错"有定义

- **来源**：[[RAG系列05：LLM抽取的知识怎么保证正确]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.5
- **状态**：active
- **证据类型**：理论

> 五层的检查方式：有据——抽取时带来源片段再做字符串匹配；忠实——LLM 判定 + 人工抽样；合规——按定义域、值域、基数校验，要有本体；完整——按"实体类型 × 属性"列覆盖清单、与主数据对账，要有本体和主数据；真实——来源的权威等级、时效、与结构化数据对照，要有人对数据负责。GraphRAG 的关系能点回原文，回答的是有据（见 [[graphrag]]）；客户担心的是后三层。有了"含有"一端必须是产品、另一端必须是成分这类约束，违反了就是错，不需要专家逐条看；完整变成可机器统计的覆盖清单，与 [[ontology-coverage-testing]] 同一思路。作者自述"是我目前的判断，不是结论"。

### Claim: 结构化主数据是最便宜的"标准答案"——ERP、PIM、物料主数据里的含量、代码、别名、上市日期，可以直接和文档抽取的同一事实对账；对账的前提是实体先挂上标准 ID

- **来源**：[[RAG系列05：LLM抽取的知识怎么保证正确]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.5
- **状态**：active
- **证据类型**：理论

> 对不上的标出来交给人看。这与本页"统一 ID 是本体的前提，不是本体的产物"一条呼应：只有实体挂上了主数据管理给出的标准 ID，对账才做得起来。

### Claim: 专家定栏目、LLM 往栏目里填——专家时间只花在三处：定 5~10 个实体类型与关系（从主数据表或 LLM 草稿删改）、裁决栏目外的候选池、给出黄金集与分层抽样判卷标准；与 PIKE-RAG 的关系是"本体做骨架、PIKE 供血"

- **来源**：[[RAG系列05：LLM抽取的知识怎么保证正确]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.35
- **状态**：active
- **证据类型**：理论

> 对接五处：切分边界与实体边界对齐；标签类别取自实体类型、别名作"问法 ↔ 术语"映射种子；原子问题按"实体类型 × 属性或关系"模板生成，覆盖率第一次机器可判，schema 外保留开放原子问题兜底；蒸馏层按本体封闭抽取、做实体消解，定量与比较类问题走确定性查询；在线分解沿本体关系路径规划跳数。产品上：结构化事实进 Fabric IQ 本体（preview，见 [[fabric-iq]]），非结构化文档按 PIKE 方式进 AI Search，两者作 Foundry IQ 知识源并列路由。作者标为探索方向，下一步按 [[graphrag]] 里四组对照实验（开放抽取 / 本体约束 / 加专家回流）验证；尚无实测，置信度据此压低。PIKE-RAG 本身缺什么见 [[pike-rag]]。

### Claim: 知识对了，答案也不一定对——黄金集始终检查端到端结果；精确型问题尽量让答案来自确定性路径（本体上固定步数的查询、带出处的原子问题命中），整体性问题的综述无法逐句验证，就把来源和覆盖范围告诉用户

- **来源**：[[RAG系列05：LLM抽取的知识怎么保证正确]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.4
- **状态**：active
- **证据类型**：理论

> 检索漏了、分解走偏了、模型把两条正确的知识拼出错误结论，都会让知识全对的系统答错。文章列出五个未解问题：候选池增长多快专家就审不过来、忠实率抽多少条才有可信区间（按实体类型还是按来源分层）、LLM 判忠实度的判官错误率怎么测（是否要人工小样本校准，见 [[llm-as-a-judge]]）、原文冲突时权威等级与时效元数据谁来维护、本体改版后已抽实例要不要重抽。

## 冲突与演进

- 2026-12-09：/extract-knowledge 收入 RAG 系列 05：新增 4 条（正确性五层与"让错有定义"、主数据对账、专家三处投入与 PIKE 对接、答案层正确与未解问题）。"正确性五层"不单独建页（仅 1 篇，作者自述为判断），记入 HOLD。
- 2026-12-06：/extract-knowledge 收入 Ontology 系列 01、02（含 12-05 补充的 OWL 语义、传递与关系链、DAX 与语义模型段落）：新增 9 条（存储上即外键、意思写在哪与语义层定义、关系两层与实例四来源、统一 ID 是前提、加关系成本与共用定义、OWL 模型论语义、OWL 2 QL 边界、五条执行路线、语义模型 vs 本体）。Fabric IQ 新版内容拆到 [[fabric-iq]]（alias 随之移走；同日一度加 alias「语义层」，又撤掉——语义层管"怎么算"、本体管"是什么"，不等同）；旧版两条修订："可推理、可行动"加新版限定，"Graph 自动生成"改为按需物化。覆盖测试做法建方法页 [[ontology-coverage-testing]]。
- 2026-11-24：/extract-knowledge 厚度补抽第二批：Palantir 数据本体论 +3（与 DDD、Data Mesh 的分工，三步落地路径与三层活模型，深度实施与版本协调）。
- 2026-11-24：/extract-knowledge 厚度补抽 Palantir Ontology 工程实践：新增四类构件与读写统一、在 AI 平台里的三重角色、与 Fabric IQ 的定位差别三条。
- 2026-08-04：回补 Fabric IQ Graph 深潜章节——LPG 引擎、GQL、语义路由/计算层分工、表到图转换与当前限制；页面由 stale 注入新活跃证据。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、确认 2

## 关联概念

- [[ontology-philosophy]] — `implements` 本体论在企业数据语义层的落地
- [[rag-architecture-comparison]] — `grounds` Ontology 是企业级 RAG 的语义基础层
- [[fabric-iq]] — `part-of` 实例：Fabric 上数据不动的虚拟语义层（新版边界见该页）
- [[ontology-coverage-testing]] — `part-of` 落地验证：按执行方式逐元素标注、绑定检查、按关系路径出题
- [[graphrag]] — `contrasts` 有栏目没内容 vs 有内容没栏目；关系实例的"从文档抽取"一类
- [[pike-rag]] — `contrasts` 本体给实体节点、类型化的边和实体消解，PIKE 给往栏目里填的内容——"本体做骨架、PIKE 供血"

## 来源日记

- [[Microsoft-Fabric-IQ与本体论]] — Fabric IQ Ontology
- [[Fabric-IQ本体管理实操]] — 实操解析
- [[Palantir-Ontology的工程实践]] — Palantir 实践
- [[Palantir数据本体论：从概念到产品]] — 深度解析
- [[Ontology系列01：本体不只是外键]] — 存储上即外键、意思写在哪、关系两层、统一 ID、加关系成本
- [[Ontology系列02：本体能翻译成多少SQL]] — OWL 语义与 OWL 2 QL 边界、五条执行路线、语义模型与 DAX、两家产品路线
- [[2026-12-03-周四]] — Ontology 系列 01~03 成文
- [[RAG系列05：LLM抽取的知识怎么保证正确]] — 正确性五层、让错有定义、主数据对账、专家三处投入、本体做骨架 PIKE 供血
- [[2026-12-08-周二]] — RAG 系列 01~05 成文
