---
title: "新版业务规则只存不执行——规则用自然语言写，ontology 不拿它跑数据也不执行动作，MCP 的 list_ontology_rules 只读；旧版的 Activator 集成新版没有，硬规则要在本体之外写成确定性检查"
id: fabric-iq-c02
tags:
  - wiki
  - claim
---

### Claim: 新版业务规则只存不执行——规则用自然语言写，ontology 不拿它跑数据也不执行动作，MCP 的 list_ontology_rules 只读；旧版的 Activator 集成新版没有，硬规则要在本体之外写成确定性检查
- **ID**：fabric-iq-c02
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
  - 官方文档｜2026-12-06｜支持｜[learn.microsoft.com/en-us/fabric/iq/ontology/how-t](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules)
  - 推断｜2026-12-03｜支持｜[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **复核**：2026-12-06 确认——依据：Define business rules 文档 https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules ："A business rule is a natural-language definition. Ontology doesn't run the rule against data or execute actions"；"The new ontology experience doesn't currently provide direct integration with Activator"，迁移时要在本体之外另配 Activator

> 规则格式是"什么必须成立 / 不能成立 / 通常应当成立"，可挂到实体、属性和关系上（文档例子是冷链：冷柜温度高于商品最高储存温度超过 20 分钟即冷链异常）。想让规则动起来，现成选项是 Fabric operations agent，但规则仍由模型理解。"温度超标必须告警"这类硬规则要在数据管道或告警服务里落成确定性检查，自然语言规则只作软性指引。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cdffb4b1
