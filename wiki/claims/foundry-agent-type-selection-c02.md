---
title: "治理分层——身份层同源，分水岭在内容层：Prompt Agent 默认带内容防护，Hosted 要显式配置"
id: foundry-agent-type-selection-c02
tags:
  - wiki
  - claim
---

### Claim: 治理分层——身份层同源，分水岭在内容层：Prompt Agent 默认带内容防护，Hosted 要显式配置
- **ID**：foundry-agent-type-selection-c02
- **关于**：[[foundry-agent-type-selection]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Hosted agent guardrails](https://learn.microsoft.com/fil-ph/azure/foundry/agents/concepts/hosted-agent-guardrails)
  - 官方文档｜2026-11-24｜支持｜[Add guardrails to hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/add-hosted-agent-guardrails)
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent三种形态对比与选型]]
- **复核**：2026-11-24 修订——依据：[Hosted agent guardrails](https://learn.microsoft.com/fil-ph/azure/foundry/agents/concepts/hosted-agent-guardrails)、[Add guardrails to hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/add-hosted-agent-guardrails)（11-22 loop-revalidate 取证，用户裁决写回）

> 治理四层（身份、内容、审计、成本）中，身份层两类 agent 同源：都走 Entra Agent ID（blueprint + per-agent Service Principal），Hosted 的身份层不弱反强（容器内代码也用同一身份体系）。分水岭在内容层，但不再是"有没有"，而是"默认带还是要显式配"：Prompt Agent 默认带 Prompt Shield / Content Filter；Hosted 可以选配平台 guardrail（`rai_config`），不配就没有，配了不写 policy 名时用 DefaultV2，policy ID 写错会 fail open（等于没防护且不报错）。另有一项仅 Hosted 适用的出站 egress 控制。原记录"Hosted 内容安全完全自理"已不成立。"Hosted 治理弱"的笼统说法是错的，必须分层说。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 efb0b1c2
