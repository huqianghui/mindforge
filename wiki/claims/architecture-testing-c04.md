---
title: "Baseline MCP Server 是专为 Vibe Coding 时代设计的架构门禁"
id: architecture-testing-c04
tags:
  - wiki
  - claim
---

### Claim: Baseline MCP Server 是专为 Vibe Coding 时代设计的架构门禁
- **ID**：architecture-testing-c04
- **关于**：[[architecture-testing]]
- **来源**：[[Vibe-Coding系列11：架构测试全景]]
- **首次出现**：2026-04-23
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/stewartjarod/baseline](https://github.com/stewartjarod/baseline)｜官方仓库
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列11：架构测试全景]]
- **复核**：2026-11-07 确认——依据：依据：GitHub stewartjarod/baseline README——Rust 单二进制，baseline mcp 以 stdio 运行 MCP server 并暴露工具 https://github.com/stewartjarod/baseline

> Baseline 能作为 MCP Server 运行，让 Coding Agent（Cursor、Claude Code 等）在生成代码时直接查询架构规则，实现"生成时即遵守"。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a9bacbb0
