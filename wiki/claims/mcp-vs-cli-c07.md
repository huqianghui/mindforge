---
title: "MCP 的非典型用法——同一产品内部 CLI↔native helper 的解耦协议"
id: mcp-vs-cli-c07
tags:
  - wiki
  - claim
---

### Claim: MCP 的非典型用法——同一产品内部 CLI↔native helper 的解耦协议
- **ID**：mcp-vs-cli-c07
- **关于**：[[mcp-vs-cli]]、[[model-context-protocol]]
- **来源**：[[Codex-Desktop系列04：Computer-Use藏身之处]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者对 Codex Desktop 的拆解观察，来自系列实测；库内无后续修订 wiki/concepts/mcp-vs-cli.md

> Codex Desktop 的 Computer Use 调用链（bundled CLI → computer-use plugin → **MCP** → SkyComputerUseClient/Service → macOS Accessibility；2026-11 起入口换成 unified-computer-use 插件的 `cua_repl` MCP server，见 [[computer-use]] 分发链一条的修订）展示了 MCP 的第三种角色：既不是"跨应用接第三方工具"、也不是与 CLI 对垒的外部工具接入路线，而是**同一产品内部两个第一方组件之间的进程间解耦协议**——plugin 的 `.mcp.json` 把 MCP server 的 command 直接指向同一 App bundle 里的 native 可执行文件。对选型框架的含义：MCP 的协议价值不只在开放生态互操作，也在"把平台专有 runtime（受签名、TCC 权限、进程树绑定的 native 能力）与可开源的 agent 引擎干净分层"——CLI 一侧保持开源与可移植，重能力收进专有 helper，两者之间只剩一个标准协议界面。
