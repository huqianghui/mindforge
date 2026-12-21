---
title: "Plugin 是分发单元不是运行时单元"
id: claude-code-extension-system-c03
tags:
  - wiki
  - claim
---

### Claim: Plugin 是分发单元不是运行时单元
- **ID**：claude-code-extension-system-c03
- **关于**：[[claude-code-extension-system]]
- **来源**：[[Claude-Code系列06：Plugin生态与开发]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code 官方文档 Plugins https://code.claude.com/docs/en/plugins：运行时 skill/agent/command 以独立条目进入 context，MCP 随 plugin 启停

> 安装后被"拆包"，运行时 model 看到的是独立的 tool/skill/command，完全不感知"Plugin"概念。
