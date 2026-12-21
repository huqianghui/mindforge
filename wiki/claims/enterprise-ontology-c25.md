---
title: "OntologyBench 按 Palantir Foundry 与 Apache Ossie 把企业本体定义成三层——O 本体层（实体、关系、继承、约束，与存储无关）、S 语义层（文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值）、M 映射层（哪列识别哪个实体、承担哪个角色）；最容易混的是\"关系\"与\"连接\"，定义放在哪和谁来执行也是两件事"
id: enterprise-ontology-c25
tags:
  - wiki
  - claim
---

### Claim: OntologyBench 按 Palantir Foundry 与 Apache Ossie 把企业本体定义成三层——O 本体层（实体、关系、继承、约束，与存储无关）、S 语义层（文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值）、M 映射层（哪列识别哪个实体、承担哪个角色）；最容易混的是"关系"与"连接"，定义放在哪和谁来执行也是两件事
- **ID**：enterprise-ontology-c25
- **关于**：[[enterprise-ontology]]、[[ontology-learning]]、[[apache-ossie]]、[[semantic-layer]]
- **关于关系**：[[enterprise-ontology]] `part-of` [[semantic-layer]]；[[semantic-layer]] `part-of` [[enterprise-ontology]]
- **来源**：[[2026-12-14-LLM能把本体建到哪一步]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **置信度**：0.75
- **状态**：active
- **证据类型**：实验论文（定义）+ 判断（与 OWL 的对应）
- **复核**：2026-12-14 核对——依据：arXiv 2612.10226v1 §3.1 与 §3.3：三层存成三个互相引用的 YAML（Ossie 的 semantic_model、mapping、ontology），原始数据湖需要的解析规则、非等值连接、编码含义、条件映射放在 Ossie 官方 custom_extensions 下；O 层写的 SQL 约束由 DuckDB 执行

> 例：订单有"下单客户"关系是 O 层；`orders.customer_id` 指向下单客户、`bill_to_customer_id` 指向"账单客户"这个不同角色是 M 层；两表按哪个键 JOIN、一对多是 S 层。只知道两表能连上，仍可能把账单客户当成下单客户。按 OWL 的用法，最接近"本体"本身的是 O 层，S、M 让领域模型接上真实数据——和本页"本体是与存储解耦、映射回底层数据的语义层"一条一致，只是 OntologyBench 把映射和读取规则也算进了企业本体。换成 OWL 架构，公理给推理机、映射交给 R2RML 一类工具、连接和聚合交给 SQL 引擎；已有的数据库视图、数据目录、BI 语义模型能提供其中一部分。下游实验显示 S、M 层准确比 O 层丰富更重要，见 [[ontology-learning]]。
