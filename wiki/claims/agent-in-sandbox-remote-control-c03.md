---
title: "交互模式下沙箱不能挂起——要关自动挂起，长期按运行状态计费；脚本模式用完即挂起"
id: agent-in-sandbox-remote-control-c03
tags:
  - wiki
  - claim
---

### Claim: 交互模式下沙箱不能挂起——要关自动挂起，长期按运行状态计费；脚本模式用完即挂起
- **ID**：agent-in-sandbox-remote-control-c03
- **关于**：[[agent-in-sandbox-remote-control]]
- **来源**：[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 隧道是出站连接，连着用时沙箱也可能被判空闲挂起，所以要 `--auto-suspend disable`；一台沙箱一个常驻 agent host，大批量并发任务不划算。
