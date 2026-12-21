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
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[Connect Claude Code to tools via MCP](https://docs.anthropic.com/en/docs/claude-code/mcp)：tool search 默认延迟加载 MCP 工具定义，CLI 单 Bash 工具的省 token 优势仍在但差距缩小

> 只需单个 Bash tool 定义，model 利用预训练知识理解命令行工具。
