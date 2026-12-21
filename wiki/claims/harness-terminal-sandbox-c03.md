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
- **置信度**：0.6
- **状态**：active

> 本机跑时，被送去云沙箱的只是部分命令，agent 其余动作只能靠终端沙箱与权限管——系列 12 里必须额外禁止 agent 在本机跑 python，正因为 skill 只教它用沙箱、不阻止它本地执行。住进 ACA 后关掉终端沙箱的前提是出站策略真的配了，ACA 默认出站不限制。
