---
title: "Azure MCP Server 覆盖 40+ 服务、59 个工具（按服务命名空间合并）"
id: azure-copilot-ecosystem-c03
tags:
  - wiki
  - claim
---

### Claim: Azure MCP Server 覆盖 40+ 服务、59 个工具（按服务命名空间合并）
- **ID**：azure-copilot-ecosystem-c03
- **关于**：[[azure-copilot-ecosystem]]
- **来源**：[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Azure Skills Plugin - Let's Get Started!](https://devblogs.microsoft.com/all-things-azure/azure-skills-plugin-lets-get-started)｜数字待确认：来源文章另一处写 35+ 服务、200+ 工具
  - 推断｜2026-04-13｜支持｜[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **复核**：2026-11-07 修订——依据：[Azure Skills Plugin - Let's Get Started!](https://devblogs.microsoft.com/all-things-azure/azure-skills-plugin-lets-get-started)

> 开源（MIT），兼容所有 MCP 客户端（Claude Code、GitHub Copilot、Cursor、Windsurf 等）——这是 AI agent 访问 Azure 的通用编程接口。

> **2026-11-07 修订**：官方博客的当前数字是 40+ 个 Azure 服务、59 个工具（工具按服务命名空间合并，单个工具下含多个操作），并已包含 Microsoft Foundry（模型目录、部署、agent 管理）；接入方式除 IDE 外还有 GitHub Copilot CLI、SDK、cloud agent 与 Docker。原文“200+ 工具”是合并前的口径。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3650cdd6
