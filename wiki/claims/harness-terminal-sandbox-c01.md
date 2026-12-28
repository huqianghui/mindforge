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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列15：几种沙箱的区分]]
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
  - 官方文档｜2026-12-28｜支持｜[Sandbox Copilot agent sessions | VS Code](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)｜"Sandboxing isn't a virtual machine, a user-account boundary, or a replacement for endpoint security"；默认不拦出站；Allow all 不关沙箱
  - 官方文档｜2026-12-28｜限定｜[Sandbox Copilot agent sessions | VS Code](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)｜沙箱还可覆盖会话管理的 MCP 与语言服务器；Windows 为实验性；企业策略可强制开启并限制访问
- **复核**：2026-12-28 确认——依据：[Sandbox Copilot agent sessions | VS Code](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)

> 依据 VS Code 的 agent sandboxing 文档（现为 Sandbox Copilot agent sessions，针对 Copilot harness）：它不是 VM、不是用户账号边界，也不替代终端安全软件；不覆盖 agent 的每个工具；保存某条命令的批准不会让只读目录变可写；出站要另外配置。各 harness 各管各的，VS Code 文档提醒不要把某个权限模式当成"命令已经在沙箱里"的证明。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f81d7479
- 2026-12-28 16:18｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Sandbox Copilot agen…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：VS Code 官方文档（页面已迁到新地址、标题改为 Sandbox Copilot agent sessions）原句仍逐项支持：不是 VM / 用户账号边界 / 终端安全软件替代品、不覆盖每个工具、Allow all 与保存批准不改沙箱、默认不拦出站。｜校验 eeec4257
