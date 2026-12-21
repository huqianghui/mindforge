---
title: "Foundry Agents 侧 Skill 加载三路径均未文档化打通——toolbox 不可变版本 + 显式 publish 是治理特征"
id: azure-copilot-ecosystem-c08
tags:
  - wiki
  - claim
---

### Claim: Foundry Agents 侧 Skill 加载三路径均未文档化打通——toolbox 不可变版本 + 显式 publish 是治理特征
- **ID**：azure-copilot-ecosystem-c08
- **关于**：[[azure-copilot-ecosystem]]、[[foundry-agent-service]]、[[skill-pattern]]
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：outdated
- **复核**：2026-11-07 退役——依据：[Use skills with Microsoft Foundry agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)、[What is Toolbox in Microsoft Foundry?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)

> Foundry 的 skill 分发走 toolbox（不可变版本 + 显式 publish，治理优先），但 Prompt Agent 消费 skill 的三条候选路径——toolbox 挂 skill 的 MCP Resources 消费、直接注入、Responses API shell tool——截至 2026-07-31 复核没有一条文档化可走通；Responses API 的 shell tool（`container_auto`：Debian 12 容器、默认断网）是真执行环境但属 API 侧非 Agents 侧。根因是 harness 实现权：托管 harness 是平台封闭代码（详见 [[foundry-agent-type-selection]]）。对照 Copilot Studio 一个产品里就有三种 harness 可选——选 harness 就是选行为语义。

> **2026-11-07 退役**：已被文档化的路径取代——skill 存在项目级目录、有不可变版本，挂到 toolbox 后以 MCP Resources 暴露，agent 按 advertise → load → read resources 三步按需加载；Toolbox 支持矩阵里 skill 的直接集成标注为“用 Microsoft Copilot harness 的 Prompt Agent 支持”。“由 harness 实现权决定”的根因判断仍成立，现行结论见 [[foundry-agent-service]] 的 skill Claim。
