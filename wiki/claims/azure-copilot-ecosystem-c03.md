---
title: "Azure MCP Server 按服务命名空间组织工具——默认每个服务一个工具，工具总数随模式和版本变化，以 azmcp tools list 为准"
id: azure-copilot-ecosystem-c03
tags:
  - wiki
  - claim
---

### Claim: Azure MCP Server 按服务命名空间组织工具——默认每个服务一个工具，工具总数随模式和版本变化，以 azmcp tools list 为准
- **ID**：azure-copilot-ecosystem-c03
- **关于**：[[azure-copilot-ecosystem]]
- **来源**：[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-12-23
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Azure Skills Plugin - Let's Get Started!](https://devblogs.microsoft.com/all-things-azure/azure-skills-plugin-lets-get-started)｜11 月口径：40+ 服务、59 个工具（namespace 模式）
  - 推断｜2026-04-13｜支持｜[[Azure-Copilot生态：Skills、MCP与Agents的协作]]｜文中"35+ 服务、200+ 工具"是 4 月口径
  - 官方文档｜2026-12-23｜支持｜[Azure MCP Server README](https://github.com/microsoft/mcp/blob/main/servers/Azure.Mcp.Server/README.md)｜官方仓库：45+ Azure service areas
  - 第三方文章｜2026-12-23｜支持｜[Azure MCP Server: Setup, Features & Alternatives](https://bestmcptools.org/servers/azure-mcp)｜2.0 发布时微软公布 57 个服务、276 个工具（all 模式）；3.0 未公布总数
- **复核**：2026-11-07 修订——依据：[Azure Skills Plugin - Let's Get Started!](https://devblogs.microsoft.com/all-things-azure/azure-skills-plugin-lets-get-started)

> 开源（MIT），兼容所有 MCP 客户端（Claude Code、GitHub Copilot、Cursor、Windsurf 等）——这是 AI agent 访问 Azure 的通用编程接口。

> **2026-12-23 修订**：工具数取决于运行模式——默认 namespace 模式每个服务一个工具（11 月博客的 59 个即此口径），all 模式每个操作一个工具（2.0 发布时 276 个）；官方 README 当前写 45+ 个服务领域，3.0 新增 Backup、SRE Agent 等命名空间、未公布总数。不写死数字，以 `azmcp tools list` 为准。

> **2026-11-07 修订**：官方博客的当前数字是 40+ 个 Azure 服务、59 个工具（工具按服务命名空间合并，单个工具下含多个操作），并已包含 Microsoft Foundry（模型目录、部署、agent 管理）；接入方式除 IDE 外还有 GitHub Copilot CLI、SDK、cloud agent 与 Docker。原文“200+ 工具”是合并前的口径。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3650cdd6
- 2026-12-23 11:34｜Claude Code（复核）｜论断 Azure MCP Server 覆盖 40+ 服务、59 个工具（按服务命名…→Azure MCP Server 按服务命名空间组织工具——默认每个服务一个工…；新增证据 官方文档/支持、第三方文章/支持；证据说明改动 官方文档 2026-11-07；证据说明改动 推断 2026-04-13；引文改写｜等级 待验证→可用；置信度 0.5→0.75｜用户要求核对数字：查官方 README 与发布资料，数字随模式和版本变化，改为不写死｜校验 92d3b824
