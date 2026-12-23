---
title: "Azure 编程化 Agentic 路径 = Azure Skills + Azure MCP Server + CLI"
id: azure-copilot-ecosystem-c02
tags:
  - wiki
  - claim
---

### Claim: Azure 编程化 Agentic 路径 = Azure Skills + Azure MCP Server + CLI
- **ID**：azure-copilot-ecosystem-c02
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
  - 官方文档｜2026-11-07｜支持｜[What is the Azure MCP Server?](https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/overview)
  - 推断｜2026-04-11｜支持｜[[2026-04-11-周六]]
  - 官方文档｜2026-11-07｜支持｜[microsoft/azure-skills](https://github.com/microsoft/azure-skills)｜官方仓库
  - 官方文档｜2026-11-07｜支持｜[microsoft/mcp（Azure MCP Server）](https://github.com/microsoft/mcp)｜官方仓库
- **复核**：2026-11-07 修订——依据：[What is the Azure MCP Server?](https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/overview)

> agenticInfraOps 推荐集成方案：Azure MCP Server 做查询（40+ 服务、59 个工具）+ az/azd/terraform CLI 做部署执行 + Azure Skills 的 AKS 诊断剧本做故障排查。Azure Skills 现有 26+ 个可复用 skill（写作时为 22 个，含 AKS 故障排查、GPU 选型）。

> **2026-11-07 修订**：Azure Skills Plugin 现在打包 26+ 个可复用 skill（azure-prepare、azure-validate、azure-deploy、azure-diagnostics、azure-cost 等），配合 Azure MCP Server 与 Foundry MCP Server 使用；路径本身不变。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d6e51d73
