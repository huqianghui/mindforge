---
title: "Agent Loop 核心只需 30 行 Python"
id: agent-loop-architecture-c01
tags:
  - wiki
  - claim
---

### Claim: Agent Loop 核心只需 30 行 Python
- **ID**：agent-loop-architecture-c01
- **关于**：[[agent-loop-architecture]]
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **复核**：2026-11-07 确认——依据：shareAI-lab/learn-claude-code 与 mini-claude-code README 仍以 while 循环（stop_reason!=tool_use 返回，否则执行工具并回灌）为核心：https://github.com/shareAI-lab/learn-claude-code

> while 循环 + model 调用 + 工具执行 + 结果回灌，"One loop & Bash is all you need"。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 58640ac2
