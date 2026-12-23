---
title: "CLI 方式 token 效率极高"
id: mcp-vs-cli-c02
tags:
  - wiki
  - claim
---

### Claim: CLI 方式 token 效率极高
- **ID**：mcp-vs-cli-c02
- **关于**：[[mcp-vs-cli]]
- **来源**：[[MCP-vs-CLI：重新审视MCP]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[Connect Claude Code to tools via MCP](https://docs.anthropic.com/en/docs/claude-code/mcp)
  - 推断｜2026-04-13｜支持｜[[MCP-vs-CLI：重新审视MCP]]
- **复核**：2026-11-22 确认——依据：[Connect Claude Code to tools via MCP](https://docs.anthropic.com/en/docs/claude-code/mcp)：tool search 默认延迟加载 MCP 工具定义，CLI 单 Bash 工具的省 token 优势仍在但差距缩小

> 只需单个 Bash tool 定义，model 利用预训练知识理解命令行工具。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 784fc7a9
