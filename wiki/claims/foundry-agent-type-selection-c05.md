---
title: "Skill 支持是 Runtime 归属主线的新证据——Prompt Agent 文档级矛盾，根因是 harness 控制权"
id: foundry-agent-type-selection-c05
tags:
  - wiki
  - claim
---

### Claim: Skill 支持是 Runtime 归属主线的新证据——Prompt Agent 文档级矛盾，根因是 harness 控制权
- **ID**：foundry-agent-type-selection-c05
- **关于**：[[foundry-agent-type-selection]]、[[agent-harness]]、[[skill-pattern]]
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[What is Toolbox in Microsoft Foundry?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
  - 官方文档｜2026-11-07｜支持｜[Use skills with Microsoft Foundry agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  - 推断｜2026-07-30｜支持｜[[Foundry-Toolbox与Skills解析]]
- **复核**：2026-11-07 修订——依据：[What is Toolbox in Microsoft Foundry?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)、[Use skills with Microsoft Foundry agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)

> agents overview 给 Prompt Agent 标 "Skill support: Yes"，但三条绑定路径（toolbox 挂 skill 的 MCP Resources 消费 / 直接注入 / Responses API shell tool）截至 2026-07-31 复核没有一条文档化可走通——skills 功能矩阵压根没有 prompt agent 列。根因不是执行环境（Agents 侧 skill 是纯文本，加载只需"读文本拼进 system prompt"），而是 **harness 实现权**：skill 加载（SEP-2640 + progressive disclosure）需要 harness 实现 client 逻辑，Prompt Agent 的托管 harness 是平台封闭代码，它没实现你就没有注入点；Hosted Agent 自己写或用 Agent Framework `AgentSkillsProvider`。这把本决策"Runtime 归属唯一主线"延伸到了 skill 能力域。

> **2026-11-07 修订**：文档级矛盾已消除——skill 经 toolbox 以 MCP Resources 加载已有文档，直接集成标注为“用 Microsoft Copilot harness 的 Prompt Agent 支持”。这反而把“harness 实现权决定 skill 能力”坐实了：同为 Prompt Agent，换上 Copilot harness 才有 skill。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 253dc459
