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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/plugins：运行时](https://code.claude.com/docs/en/plugins：运行时)
  - 推断｜2026-04-13｜支持｜[[Claude-Code系列06：Plugin生态与开发]]
- **复核**：2026-11-07 确认——依据：Claude Code 官方文档 Plugins https://code.claude.com/docs/en/plugins：运行时 skill/agent/command 以独立条目进入 context，MCP 随 plugin 启停

> 安装后被"拆包"，运行时 model 看到的是独立的 tool/skill/command，完全不感知"Plugin"概念。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cb0f3680
