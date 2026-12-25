---
title: "Azure Skills 是 MCP/CLI 共存互补的最佳实战案例"
id: mcp-vs-cli-c05
tags:
  - wiki
  - claim
---

### Claim: Azure Skills 是 MCP/CLI 共存互补的最佳实战案例
- **ID**：mcp-vs-cli-c05
- **关于**：[[mcp-vs-cli]]、[[model-context-protocol]]、[[azure-copilot-ecosystem]]
- **关于关系**：[[mcp-vs-cli]] `part-of` [[model-context-protocol]]；[[azure-copilot-ecosystem]] `implements` [[mcp-vs-cli]]
- **来源**：[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **首次出现**：2026-05-14
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[microsoft/azure-skills](https://github.com/microsoft/azure-skills)｜官方仓库
  - 推断｜2026-05-14｜支持｜[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **复核**：2026-11-22 确认——依据：[microsoft/azure-skills](https://github.com/microsoft/azure-skills)：官方插件把 skills（何时用哪条 Azure 工作流）与 Azure MCP（操作在线资源）打包，部署依赖 az / azd CLI

> Azure Skills 在剧本中预编排了 MCP/CLI 分工：关键专有 API（AppLens 诊断、Resource Health）走 MCP，常见成熟命令（azd up、terraform apply、kubectl）走 CLI。选择标准：模型是否熟悉 + CLI 有无等价命令 + 操作复杂度 + 安全敏感度。MCP 用上下文空间换取调用精确度；CLI 用模型内置知识换取上下文节省。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ac24c04c
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 mcp-vs-cli `extends` model-context-prot…→mcp-vs-cli `part-of` model-context-prot…｜不变｜关系类型按用户裁决改写：mcp-vs-cli extends model-context-protocol｜校验 6e0ab7c5
- 2026-12-25 14:23｜/edge-claims｜关于 mcp-vs-cli、model-context-protocol→mcp-vs-cli、model-context-protocol、azure…；关于关系 mcp-vs-cli `part-of` model-context-prot…→mcp-vs-cli `part-of` model-context-prot…｜不变｜边 Claim 归位：Azure Skills 是 MCP/CLI 共存互补的实战案例（2026-12-25 第三轮，用户确认准则）｜校验 f1fcb314
