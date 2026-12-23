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
- **关于关系**：[[mcp-vs-cli]] `part-of` [[model-context-protocol]]
- **来源**：[[MCP-vs-CLI：重新审视MCP]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/upstash/context7](https://github.com/upstash/context7)｜官方仓库
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/plugins](https://code.claude.com/docs/en/plugins)
  - 推断｜2026-04-13｜支持｜[[MCP-vs-CLI：重新审视MCP]]
- **复核**：2026-11-07 确认——依据：Context7 同时提供 CLI+Skills 与 MCP 两种模式 https://github.com/upstash/context7；Claude Code 官方 plugin 同时打包 skills 与 MCP Claude Code 官方文档 Plugins https://code.claude.com/docs/en/plugins

> MCP 的优势是跨应用通用性和动态工具发现；CLI 的优势是成熟 Unix 生态、零协议开销、直接进程调用。选择不是二元的。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0860cc3d
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 mcp-vs-cli `extends` model-context-prot…→mcp-vs-cli `part-of` model-context-prot…｜不变｜关系类型按用户裁决改写：mcp-vs-cli extends model-context-protocol｜校验 9657c514
