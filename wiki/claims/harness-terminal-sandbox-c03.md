---
title: "叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整个住进自己的云沙箱时再开是沙箱套沙箱，应关掉，由 VM 边界和出站策略来管"
id: harness-terminal-sandbox-c03
tags:
  - wiki
  - claim
---

### Claim: 叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整个住进自己的云沙箱时再开是沙箱套沙箱，应关掉，由 VM 边界和出站策略来管
- **ID**：harness-terminal-sandbox-c03
- **关于**：[[harness-terminal-sandbox]]
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列15：几种沙箱的区分]]
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]

> 本机跑时，被送去云沙箱的只是部分命令，agent 其余动作只能靠终端沙箱与权限管——系列 12 里必须额外禁止 agent 在本机跑 python，正因为 skill 只教它用沙箱、不阻止它本地执行。住进 ACA 后关掉终端沙箱的前提是出站策略真的配了，ACA 默认出站不限制。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 19bbf8af
