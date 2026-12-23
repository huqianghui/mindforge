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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Agents in Azure Copilot](https://learn.microsoft.com/en-us/azure/copilot/agents)
  - 推断｜2026-04-11｜支持｜[[2026-04-11-周六]]
- **复核**：2026-11-07 修订——依据：[Agents in Azure Copilot](https://learn.microsoft.com/en-us/azure/copilot/agents)

> 详细分析已整理为文章 → Azure Copilot 生态全景：Skills、MCP Server 与 Copilot Agents 的协作实践。写作时（2026-04）Azure Copilot Agents 处于 preview，仅支持 Portal UI 交互，不提供编程化 API 或 SDK 接口；当前状态见下方修订。

> **2026-11-07 修订**：Azure Copilot 的 agent 已不全是 preview——Troubleshooting、Observability 已 GA，Deployment、Optimization、Resiliency、Migration 仍在推进；对话交互仍在 Portal 的 Azure Copilot 里。Observability Agent 的后台自主运维可经 Azure Portal 或 ARM / Bicep 创建 `Microsoft.Monitor/observabilityAgents` 资源（Azure CLI 与 Terraform 暂不支持），这是第一个有资源化 / API 入口的 Azure Copilot agent；通用的 agent 调用 API / SDK 仍未见文档。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 33762f2b
