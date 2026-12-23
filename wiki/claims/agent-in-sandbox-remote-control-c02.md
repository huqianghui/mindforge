---
title: "两种遥控器的凭据位置不同——脚本模式可以做到沙箱里只有假 token；Agents window 模式下沙箱磁盘上存着隧道登录的 GitHub token"
id: agent-in-sandbox-remote-control-c02
tags:
  - wiki
  - claim
---

### Claim: 两种遥控器的凭据位置不同——脚本模式可以做到沙箱里只有假 token；Agents window 模式下沙箱磁盘上存着隧道登录的 GitHub token
- **ID**：agent-in-sandbox-remote-control-c02
- **关于**：[[agent-in-sandbox-remote-control]]
- **来源**：[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **最近核实**：2026-11-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-28｜支持｜[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]｜步骤：脚本模式下沙箱里只放假 token；Agents window 模式下凭据位置不同
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]

> 交互模式下 `copilot-runtime` 进程环境里没有 token 类变量，客户端日志里有一次针对 GitHub API 的认证记录；模型调用的授权具体怎么传进沙箱没有核实到底。能确定的只是 `~/.vscode-cli/` 下存着 token，沙箱里的代码有可能读到。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.6→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b856ed56
