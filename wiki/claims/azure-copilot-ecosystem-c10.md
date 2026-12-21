---
title: "生态里补上了\"低代码构建\"与\"应用托管\"两层——Copilot Studio 造 agent / workflow / app，app 跑在 Copilot Managed Runtime 上；浏览器里的 app 调不到 agent，两者靠共享数据或\"人直接用 agent\"衔接"
id: azure-copilot-ecosystem-c10
tags:
  - wiki
  - claim
---

### Claim: 生态里补上了"低代码构建"与"应用托管"两层——Copilot Studio 造 agent / workflow / app，app 跑在 Copilot Managed Runtime 上；浏览器里的 app 调不到 agent，两者靠共享数据或"人直接用 agent"衔接
- **ID**：azure-copilot-ecosystem-c10
- **关于**：[[azure-copilot-ecosystem]]、[[copilot-studio]]、[[copilot-managed-runtime]]
- **关于关系**：[[copilot-studio]] `part-of` [[azure-copilot-ecosystem]]；[[copilot-managed-runtime]] `part-of` [[azure-copilot-ecosystem]]
- **来源**：[[Copilot-Studio系列01：产品全景与环境]]、[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-26
- **最近更新**：2026-10-29
- **置信度**：0.75
- **状态**：active

> 两层的细节分别归口 [[copilot-studio]] 与 [[copilot-managed-runtime]]，harness 选型归口 [[copilot-studio-harness-selection]]。与本页既有的 Azure Copilot Agents / Skills / MCP 不同，这两层的地基是 Power Platform（环境、Dataverse、Connector、DLP），治理横跨 M365 与 Power Platform 两个 admin center；与 Foundry Agent Service 不在同一层（SaaS 构建产品 vs Azure agent 运行时）。
