---
title: "Azure Copilot Agents 的对话交互只在 Portal，通用调用 API/SDK 未见文档——Observability Agent 可经 ARM / Bicep 部署是例外"
id: azure-copilot-ecosystem-c01
tags:
  - wiki
  - claim
---

### Claim: Azure Copilot Agents 的对话交互只在 Portal，通用调用 API/SDK 未见文档——Observability Agent 可经 ARM / Bicep 部署是例外
- **ID**：azure-copilot-ecosystem-c01
- **关于**：[[azure-copilot-ecosystem]]
- **来源**：[[2026-04-11-周六]]
- **首次出现**：2026-04-11
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **复核**：2026-11-07 修订——依据：[Agents in Azure Copilot](https://learn.microsoft.com/en-us/azure/copilot/agents)

> 详细分析已整理为文章 → Azure Copilot 生态全景：Skills、MCP Server 与 Copilot Agents 的协作实践。写作时（2026-04）Azure Copilot Agents 处于 preview，仅支持 Portal UI 交互，不提供编程化 API 或 SDK 接口；当前状态见下方修订。

> **2026-11-07 修订**：Azure Copilot 的 agent 已不全是 preview——Troubleshooting、Observability 已 GA，Deployment、Optimization、Resiliency、Migration 仍在推进；对话交互仍在 Portal 的 Azure Copilot 里。Observability Agent 的后台自主运维可经 Azure Portal 或 ARM / Bicep 创建 `Microsoft.Monitor/observabilityAgents` 资源（Azure CLI 与 Terraform 暂不支持），这是第一个有资源化 / API 入口的 Azure Copilot agent；通用的 agent 调用 API / SDK 仍未见文档。
