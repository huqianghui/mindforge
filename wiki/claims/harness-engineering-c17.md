---
title: "选 harness 就是选行为语义——Copilot Studio 三 harness 并存；扩展机制\"离模型越近越可移植\""
id: harness-engineering-c17
tags:
  - wiki
  - claim
---

### Claim: 选 harness 就是选行为语义——Copilot Studio 三 harness 并存；扩展机制"离模型越近越可移植"
- **ID**：harness-engineering-c17
- **关于**：[[harness-engineering]]、[[agent-harness]]、[[copilot-studio]]
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-24
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 修订——依据：[Copilot Studio agents overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-overview)、[Harnesses overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)（11-22 loop-revalidate 取证，用户裁决写回）

> Copilot Studio 一个产品里并存多种 harness，官方现行组成是 Microsoft Copilot harness、Customer Conversation harness、standard harness，原来的经典编排与生成式编排都已归入 standard（概览页另一处写作 GitHub Copilot harness，官方口径尚未统一；原记录"经典低代码编排、生成式编排、Copilot 运行时"三分已过时）。同一 agent 配置换 harness 跑出不同行为——"选 harness 就是选行为语义"的直接产品证据。由此得出跨 harness 可移植性分层：**skill（纯文本指令）与 MCP（协议标准）可移植性高；instructions/system prompt 中等（各平台注入方式不同）；subagent、hook、plugin 可移植性低（深度绑定特定 harness 实现）**。规律一句话："离模型越近越可移植"——离模型近的资产只依赖模型能读文本，离模型远的资产依赖 harness 私有机制。资产投资应优先沉淀在可移植层。
