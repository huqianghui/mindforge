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
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：shareAI-lab/learn-claude-code 与 mini-claude-code README 仍以 while 循环（stop_reason!=tool_use 返回，否则执行工具并回灌）为核心：https://github.com/shareAI-lab/learn-claude-code

> while 循环 + model 调用 + 工具执行 + 结果回灌，"One loop & Bash is all you need"。
