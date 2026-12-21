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
- **置信度**：0.8
- **状态**：active
- **复核**：2026-11-07 确认——依据：[Azure Skills Plugin - Let's Get Started!](https://devblogs.microsoft.com/all-things-azure/azure-skills-plugin-lets-get-started)（skill 是不执行代码的指令文件，插件另配 azure 与 context7 两个 MCP server）

> Azure Skills = 经验丰富的架构师（知道做什么、什么顺序、遇到问题怎么处理）。Azure MCP Server = 监控仪表盘（看到实时状态）。CLI = 操作台按钮（执行变更）。Skills 通过 plugin.json 将三层能力打包：注入 SKILL.md 剧本 + 启动 Azure MCP Server + 启动 Context7 MCP。
