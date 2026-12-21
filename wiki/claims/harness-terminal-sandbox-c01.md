---
title: "终端沙箱是策略级限制、不是虚拟机——只管终端命令及其子进程，默认不拦出站网络；权限级别与沙箱互相独立，Allow all 不会关掉已开启的沙箱"
id: harness-terminal-sandbox-c01
tags:
  - wiki
  - claim
---

### Claim: 终端沙箱是策略级限制、不是虚拟机——只管终端命令及其子进程，默认不拦出站网络；权限级别与沙箱互相独立，Allow all 不会关掉已开启的沙箱
- **ID**：harness-terminal-sandbox-c01
- **关于**：[[harness-terminal-sandbox]]
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 依据 VS Code 的 agent sandboxing 文档：它不是 VM、不是用户账号边界，也不替代终端安全软件；不覆盖 agent 的每个工具；保存某条命令的批准不会让只读目录变可写；出站要另外配置。各 harness 各管各的，VS Code 文档提醒不要把某个权限模式当成"命令已经在沙箱里"的证明。
