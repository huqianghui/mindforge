---
title: "coding agent 身边同时有四种\"沙箱\"，墙的位置与归属完全不同、彼此不替代——harness 终端沙箱（本机策略级）、桌面应用内置 VM、厂商托管的云端沙箱、自己掌控的云上沙箱"
id: agent-sandbox-c24
tags:
  - wiki
  - claim
---

### Claim: coding agent 身边同时有四种"沙箱"，墙的位置与归属完全不同、彼此不替代——harness 终端沙箱（本机策略级）、桌面应用内置 VM、厂商托管的云端沙箱、自己掌控的云上沙箱
- **ID**：agent-sandbox-c24
- **关于**：[[agent-sandbox]]、[[harness-terminal-sandbox]]、[[agent-harness]]
- **关于关系**：[[agent-sandbox]] `contrasts` [[harness-terminal-sandbox]]；[[harness-terminal-sandbox]] `contrasts` [[agent-sandbox]]；[[harness-terminal-sandbox]] `part-of` [[agent-harness]]
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列15：几种沙箱的区分]]
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]

> 接上自己的云沙箱，不会让桌面应用改用它（桌面 VM 由应用管、删了会重下），也不会改变厂商 Cloud 会话的配置（VS Code 文档：本地沙箱和审批设置不配置云端服务）；每一种都要在自己的入口单独配置和核实。叠加规则见 [[harness-terminal-sandbox]]。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fbd66f0f
- 2026-12-25 14:23｜/edge-claims｜关于 agent-sandbox、harness-terminal-sandbox→agent-sandbox、harness-terminal-sandbox、…；关于关系 agent-sandbox `contrasts` harness-termi…→agent-sandbox `contrasts` harness-termi…｜不变｜边 Claim 归位：四种沙箱里 harness 终端沙箱是本机策略级、归 harness（2026-12-25 第三轮，用户确认准则）｜校验 ca6af623
