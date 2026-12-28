---
title: "本体在 AI 平台里承担三件事——把 LLM 的回答锚定在定义好的实体与关系上、把已有业务流程变成 AI 可调用的工具、把 AI 决策带着人工审核与审计写回业务系统"
id: enterprise-ontology-c09
tags:
  - wiki
  - claim
---

### Claim: 本体在 AI 平台里承担三件事——把 LLM 的回答锚定在定义好的实体与关系上、把已有业务流程变成 AI 可调用的工具、把 AI 决策带着人工审核与审计写回业务系统
- **ID**：enterprise-ontology-c09
- **关于**：[[enterprise-ontology]]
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
  - 官方文档｜2026-12-28｜支持｜[AIP Logic Blocks 文档](https://www.palantir.com/docs/foundry/logic/blocks)｜AIP Logic leverages three categories of Ontology-driven tools - data, logic, and action；LLMs can only ask to use tools, and these tool calls are then executed by AIP Logic within the invoking user's permissions
  - 官方文档｜2026-12-28｜支持｜[AIP Logic 总览](https://palantir.com/docs/foundry/logic/overview)｜Logic functions can also be automated so that Ontology edits can be automatically applied or staged for human review；[Palantir AIP 总览](https://www.palantir.com/docs/foundry/aip/overview/)：AIP provides tools for generating detailed audit trails。写回 ERP、边缘设备的具体对象本轮未单独核
- **复核**：2026-12-28 确认——依据：[AIP Logic Blocks 文档](https://www.palantir.com/docs/foundry/logic/blocks)、[AIP Logic 总览](https://palantir.com/docs/foundry/logic/overview)

> Palantir AIP 的主张是把 LLM 锚定在企业本体上。三重角色：① 数据锚定，回答基于本体里的实体、属性和关系而不是自由联想，减少幻觉；② 逻辑绑定，已有的业务流程、机器学习模型、优化工具成为 AI 能调用的工具，比如分析供应链风险时直接调用已定义的"重新平衡库存"动作，不用另开接口；③ 动作同步，把决策写回 ERP、排程平台或边缘设备，内置人工审核和完整审计。配套能力是执行前的情景分析、限定边界内的受限自动化、人和 AI 活动的完整记录。这和 agent 平台里"边界内自主 + 审批 + 追溯"是同一套要求，区别是边界由本体里的动作类型定义。


> 2026-12-28 复核补充：AIP Logic 的工具分数据、逻辑、动作三类，LLM 只能"请求"调用，由平台按调用者权限执行；本体编辑可以自动应用，也可以先放着等人审。写回外部系统的具体对象（ERP、边缘设备）本轮没有单独核。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 15f6e030
- 2026-12-28 15:09｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 确认——依据：[AIP Logic Blocks 文档]…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：AIP Logic 文档支持三类本体工具、LLM 只能请求工具、编辑可自动应用或等人工审核；AIP 总览支持审计｜校验 a40e301c
