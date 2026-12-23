---
title: "Azure Skills 三层架构——\"脑\"（Skills）+\"眼\"（MCP）+\"手\"（CLI）"
id: azure-copilot-ecosystem-c05
tags:
  - wiki
  - claim
---

### Claim: Azure Skills 三层架构——"脑"（Skills）+"眼"（MCP）+"手"（CLI）
- **ID**：azure-copilot-ecosystem-c05
- **关于**：[[azure-copilot-ecosystem]]、[[model-context-protocol]]
- **来源**：[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **首次出现**：2026-05-14
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Azure Skills Plugin - Let's Get Started!](https://devblogs.microsoft.com/all-things-azure/azure-skills-plugin-lets-get-started)
  - 推断｜2026-05-14｜支持｜[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **复核**：2026-11-07 确认——依据：[Azure Skills Plugin - Let's Get Started!](https://devblogs.microsoft.com/all-things-azure/azure-skills-plugin-lets-get-started)（skill 是不执行代码的指令文件，插件另配 azure 与 context7 两个 MCP server）

> Azure Skills = 经验丰富的架构师（知道做什么、什么顺序、遇到问题怎么处理）。Azure MCP Server = 监控仪表盘（看到实时状态）。CLI = 操作台按钮（执行变更）。Skills 通过 plugin.json 将三层能力打包：注入 SKILL.md 剧本 + 启动 Azure MCP Server + 启动 Context7 MCP。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0fe95e28
