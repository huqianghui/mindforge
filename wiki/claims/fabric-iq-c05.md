---
title: "改本体先出提案再写入——默认 Plan 模式只发现、起草、校验、查询和预览，切到 Act 才写；补丁保留稳定 ID，命名版本可整体恢复，但不能单独撤销 agent 的某一步"
id: fabric-iq-c05
tags:
  - wiki
  - claim
---

### Claim: 改本体先出提案再写入——默认 Plan 模式只发现、起草、校验、查询和预览，切到 Act 才写；补丁保留稳定 ID，命名版本可整体恢复，但不能单独撤销 agent 的某一步
- **ID**：fabric-iq-c05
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
  - 推断｜2026-12-03｜支持｜[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
  - 官方文档｜2026-12-03｜支持｜[learn.microsoft.com/en-us/fabric/iq/ontology/how-t](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent)｜Plan / Act 两种模式
- **复核**：2026-12-06 确认——依据：ontology agent 文档："Patches preserve stable identifiers (IDs), so downstream queries and integrations keep working"；"There's no per-operation undo… Restoring a version replaces the ontology definition rather than undoing an individual agent operation"
- **支持**：[[enterprise-ontology-c16]] — Plan / Act、补丁保留稳定 ID、命名版本，落实了"关系定义像代码一样评审、有版本"

> 从零建本体时 agent 浏览工作区、每张表抽样几行，起草实体、关系和绑定，跑结构和数据依据检查再给预览。发布后它可能提示"Test the ontology"，自己出一批代表性问题用查询回答——能当冒烟测试，但题目是模型出的、没有标准答案可比对，算不上覆盖测试。这是新版里做得最完整的一块，对应 [[enterprise-ontology]] "关系定义像代码一样评审、有版本"的要求。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 304335b4
