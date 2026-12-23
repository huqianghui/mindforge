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
- **最近核实**：2026-11-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-28｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]｜步骤：交互模式开着自动挂起时连接被断，需关闭自动挂起
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]

> 隧道是出站连接，连着用时沙箱也可能被判空闲挂起，所以要 `--auto-suspend disable`；一台沙箱一个常驻 agent host，大批量并发任务不划算。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.6→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4980a563
