---
title: "MCP 与 CLI 应共存互补"
id: mcp-vs-cli-c04
tags:
  - wiki
  - claim
---

### Claim: MCP 与 CLI 应共存互补
- **ID**：mcp-vs-cli-c04
- **关于**：[[mcp-vs-cli]]、[[model-context-protocol]]
- **关于关系**：[[mcp-vs-cli]] `extends` [[model-context-protocol]]；[[model-context-protocol]] `extends` [[mcp-vs-cli]]
- **来源**：[[MCP-vs-CLI：重新审视MCP]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Context7 同时提供 CLI+Skills 与 MCP 两种模式 https://github.com/upstash/context7；Claude Code 官方 plugin 同时打包 skills 与 MCP Claude Code 官方文档 Plugins https://code.claude.com/docs/en/plugins

> MCP 的优势是跨应用通用性和动态工具发现；CLI 的优势是成熟 Unix 生态、零协议开销、直接进程调用。选择不是二元的。
