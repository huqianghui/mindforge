---
title: "Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 的 agent 绑定只认 Prompt Agent，Copilot Studio 调 Foundry agent 要经 connected agent，治理在 Entra Agent ID 与 Agent 365 汇合"
id: foundry-agent-service-c04
tags:
  - wiki
  - claim
---

### Claim: Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 的 agent 绑定只认 Prompt Agent，Copilot Studio 调 Foundry agent 要经 connected agent，治理在 Entra Agent ID 与 Agent 365 汇合
- **ID**：foundry-agent-service-c04
- **关于**：[[foundry-agent-service]]、[[copilot-studio]]
- **关于关系**：[[foundry-agent-service]] `contrasts` [[copilot-studio]]；[[copilot-studio]] `contrasts` [[foundry-agent-service]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[Foundry-Agent三种形态对比与选型]]、[[Entra-Agent-ID的双层身份模型]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active

> Voice Live 与两类 agent 的组合方向相反：Prompt Agent 用 `agent_id` 绑定（Voice Live 在外），Hosted Agent 用 `invocations_ws`（Voice Live 作为容器内组件），`agent_id` 直连 Hosted 无文档支持。Copilot Studio 一侧，Microsoft Copilot harness（原 GitHub Copilot harness）可以把 Foundry agent 挂成 connected agent；Foundry agent 能发布进 M365 Copilot 的 Agent Store。两边的 agent 都有 Entra Agent ID，由 Agent 365 统一登记和做访问控制。选型越来越像"每一层用谁"的分层组合：员工在 M365 / Teams 里用先看 Copilot Studio，自有产品后端与外部客户用 Foundry，大脑要自己控制（自定义 planner、长期记忆、非微软模型）就上 Hosted Agent。
