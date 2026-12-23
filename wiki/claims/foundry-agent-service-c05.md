---
title: "Foundry 的 skill 是文本而不是可执行代码，能不能用 skill、怎么装进上下文取决于 harness 归谁——换上 Copilot harness 的 Prompt Agent 才能直接挂 skill"
id: foundry-agent-service-c05
tags:
  - wiki
  - claim
---

### Claim: Foundry 的 skill 是文本而不是可执行代码，能不能用 skill、怎么装进上下文取决于 harness 归谁——换上 Copilot harness 的 Prompt Agent 才能直接挂 skill
- **ID**：foundry-agent-service-c05
- **关于**：[[foundry-agent-service]]、[[agent-harness]]、[[skill-pattern]]
- **关于关系**：[[foundry-agent-service]] `uses` [[skill-pattern]]
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Use skills with Microsoft Foundry agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  - 官方文档｜2026-11-07｜支持｜[What is Toolbox in Microsoft Foundry?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
  - 推断｜2026-07-30｜支持｜[[Foundry-Toolbox与Skills解析]]
- **复核**：2026-11-07 修订——依据：[Use skills with Microsoft Foundry agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)、[What is Toolbox in Microsoft Foundry?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
- **取代**：[[azure-copilot-ecosystem-c08]] — skill 加载已有文档化路径（项目级目录、不可变版本、经 toolbox 以 MCP Resources 暴露），原"三路径均未打通"退役

> skill 存在项目级目录里、有不可变版本，挂到 toolbox 后以 MCP Resources 暴露，agent 按 advertise（名称与描述进 system prompt）→ load（需要时取全文）→ read resources 三步按需加载，任何支持 MCP Resources 的客户端都能用。直接集成只支持用 Microsoft Copilot harness 的 Prompt Agent；Hosted Agent 自带 harness，经 Toolbox MCP endpoint 取用，加载方式自己决定。Toolbox 发布是不可变版本 + 显式 publish。成本上两类调用侧计费相同，Hosted 的 container compute 买的是"改 harness 的权力"。（2026-11-07 复核：原写"Prompt Agent 侧 skill 支持在文档层面有矛盾"已过时，见 [[foundry-agent-type-selection]] 对应 Claim 的修订。）

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b55e373e
