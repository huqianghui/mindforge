---
title: "OWL 2 QL 为保证\"一定能改写成 SQL\"主动去掉了传递关系、函数性关系、关系链和同一实体声明等能力——本体能表达的比单条 SQL 多，是规范刻意砍掉这些才换来可翻译"
id: owl-c03
tags:
  - wiki
  - claim
---

### Claim: OWL 2 QL 为保证"一定能改写成 SQL"主动去掉了传递关系、函数性关系、关系链和同一实体声明等能力——本体能表达的比单条 SQL 多，是规范刻意砍掉这些才换来可翻译
- **ID**：owl-c03
- **关于**：[[owl]]
- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-13
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 规范｜2026-12-06｜支持｜[w3.org/TR/owl2-profiles/](https://www.w3.org/TR/owl2-profiles/)
  - 推断｜2026-12-03｜支持｜[[Ontology系列02：本体能翻译成多少SQL]]
- **复核**：2026-12-06 确认——依据：W3C OWL 2 Profiles 第 3 节 https://www.w3.org/TR/owl2-profiles/ ：不支持 TransitiveObjectProperty、Functional / InverseFunctional 属性、property chains、SameIndividual（还有基数限制、HasKey、并集等）；加入同一实体断言会让查询"no longer first order rewritable"；查询可"rewriting the query into an SQL query that is then answered by the RDBMS system"
- **漂移复核**：2026-12-13 确认——来源文章 12-11 只补了 OWL 命名与译名两段、把"描述本体的标准语言"改为"写本体的标准语言"，本条内容不受影响
- **支持**：[[ontology-coverage-testing-c01]] — OWL 2 QL 的改写边界是"确定性部分做严到全覆盖"的依据

> 传递关系和关系链容易混：传递是同一条关系接自己（组成 ∘ 组成 ⊑ 组成），步数不固定；关系链是几条不同关系按固定顺序接起来得到另一条关系（安装于 ∘ 属于 ⊑ 位于），传递是链的特例。难处不同——固定长度的链本身只是几次 JOIN，麻烦在它能和别的公理叠加、递归展开；传递从一开始就要求不定步数，单条非递归 SQL 写不出来。（2026-12-15 由 [[enterprise-ontology]] 移入）

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 规范/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ce5fc92d
