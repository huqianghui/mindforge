---
title: "编排正从平台上的可视化产品回到 framework 的代码层——Foundry Workflows 退役后官方指引移回 Microsoft Agent Framework 的代码级 workflow；framework 搭外层确定性流程，开放式的那一步交给 harness"
id: agent-framework-c04
tags:
  - wiki
  - claim
---

### Claim: 编排正从平台上的可视化产品回到 framework 的代码层——Foundry Workflows 退役后官方指引移回 Microsoft Agent Framework 的代码级 workflow；framework 搭外层确定性流程，开放式的那一步交给 harness
- **ID**：agent-framework-c04
- **关于**：[[agent-framework]]、[[agent-harness]]
- **关于关系**：[[agent-framework]] `produces` [[agent-harness]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]、[[Agent基础设施系列04：Framework层与三层串联]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-16
- **置信度**：0.65
- **状态**：active

> Foundry Workflows（portal 设计器 + YAML，底层就是 Microsoft Agent Framework）定于 2026-12-01 退役，确定性多 agent 协作收敛为三种机制：Hosted Agent 内用 framework / harness 的编排原语（sequential、concurrent、group-chat、handoff）、A2A 做跨团队委派、Skills 封装流程性知识——微软没有再造托管编排产品，而是把编排交还 framework 生态。对 framework 层的含义：审批、业务规则、多 agent 交接这些"事先能写清"的编排归 framework；需要"自己想办法把活干完"的那一步交给一个 harness（如 MAF workflow 的某个节点调用 GitHub Copilot SDK）。平台侧产品事实见 [[foundry-agent-type-selection]] 的 Workflow 退役 Claim。
