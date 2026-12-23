---
title: "托管沙箱也能做到\"key 不进沙箱\"——ACA 把模型 token 存进 sandbox group 的 secret，由出站代理对模型端点 Transform 改写 Authorization，沙箱里只配假 token；而经 Dev Tunnel 接 VS Code 的交互模式做不到这一点"
id: credential-out-of-sandbox-c08
tags:
  - wiki
  - claim
---

### Claim: 托管沙箱也能做到"key 不进沙箱"——ACA 把模型 token 存进 sandbox group 的 secret，由出站代理对模型端点 Transform 改写 Authorization，沙箱里只配假 token；而经 Dev Tunnel 接 VS Code 的交互模式做不到这一点
- **ID**：credential-out-of-sandbox-c08
- **关于**：[[credential-out-of-sandbox]]、[[aca-sandboxes]]
- **关于关系**：[[aca-sandboxes]] `implements` [[credential-out-of-sandbox]]
- **来源**：[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **最近核实**：2026-11-27
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-27｜支持｜[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]｜步骤：模型 token 存进 sandbox group 机密，由出站代理注入，沙箱内取不到原值
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]

> 实测 token 经 `--from-stdin` 写入 secret（不进命令行参数与进程列表），沙箱里 `ANTHROPIC_AUTH_TOKEN` 是假值，egress decisions 显示模型请求命中 `inject-model-token` 规则，直连 github 与 api.anthropic.com 都 403。代价是这条规则给所有发往该端点的请求加真 token，端点权限要收窄。对照：官方的 provider credentials 在启动时把 token 注入进沙箱；Agents window 模式下沙箱磁盘 `~/.vscode-cli/` 存着隧道登录 token。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c21d95d8
