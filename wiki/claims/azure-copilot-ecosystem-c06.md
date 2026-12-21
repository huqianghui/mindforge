---
title: "Azure Skills 预编排工具路由而非让 Agent 自行选择"
id: azure-copilot-ecosystem-c06
tags:
  - wiki
  - claim
---

### Claim: Azure Skills 预编排工具路由而非让 Agent 自行选择
- **ID**：azure-copilot-ecosystem-c06
- **关于**：[[azure-copilot-ecosystem]]
- **来源**：[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **首次出现**：2026-05-14
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **复核**：2026-11-07 确认——依据：[What is the Azure MCP Server?](https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/overview)（skills 提供结构化工作流与 guardrails、按需加载）

> SKILL.md 本质是预编排的决策树——每一步该用哪个工具已在剧本中明确规定。AKS 故障排查有显式优先级链（MCP → CLI 回退），azure-kusto 定义了四个精确回退触发条件（超时/不可用/认证失败/空结果），azure-quotas 明确声明 CLI 是唯一可靠方法。选择标准不是"读用 MCP、写用 CLI"，而是"关键专有 API 走 MCP，常见成熟命令走 CLI"。
