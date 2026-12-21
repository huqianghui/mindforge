---
title: "coding agent 身边同时有四种\"沙箱\"，墙的位置与归属完全不同、彼此不替代——harness 终端沙箱（本机策略级）、桌面应用内置 VM、厂商托管的云端沙箱、自己掌控的云上沙箱"
id: agent-sandbox-c24
tags:
  - wiki
  - claim
---

### Claim: coding agent 身边同时有四种"沙箱"，墙的位置与归属完全不同、彼此不替代——harness 终端沙箱（本机策略级）、桌面应用内置 VM、厂商托管的云端沙箱、自己掌控的云上沙箱
- **ID**：agent-sandbox-c24
- **关于**：[[agent-sandbox]]、[[harness-terminal-sandbox]]
- **关于关系**：[[agent-sandbox]] `contrasts` [[harness-terminal-sandbox]]；[[harness-terminal-sandbox]] `contrasts` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 接上自己的云沙箱，不会让桌面应用改用它（桌面 VM 由应用管、删了会重下），也不会改变厂商 Cloud 会话的配置（VS Code 文档：本地沙箱和审批设置不配置云端服务）；每一种都要在自己的入口单独配置和核实。叠加规则见 [[harness-terminal-sandbox]]。
