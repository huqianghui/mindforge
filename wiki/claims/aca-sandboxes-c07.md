---
title: "沙箱里可以跑 code tunnel，把这台 microVM 接进 VS Code Agents window 当远程主机；但 harness 的终端沙箱在里面因缺 /dev/net/tun 起不来，要关掉"
id: aca-sandboxes-c07
tags:
  - wiki
  - claim
---

### Claim: 沙箱里可以跑 code tunnel，把这台 microVM 接进 VS Code Agents window 当远程主机；但 harness 的终端沙箱在里面因缺 /dev/net/tun 起不来，要关掉
- **ID**：aca-sandboxes-c07
- **关于**：[[aca-sandboxes]]、[[harness-terminal-sandbox]]
- **关于关系**：[[harness-terminal-sandbox]] `contrasts` [[aca-sandboxes]]
- **来源**：[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **最近核实**：2026-11-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-28｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]｜步骤：沙箱内运行 code tunnel，接入 VS Code Agents window

> 用自带 VS Code CLI 的 `azure-dev` 镜像，关掉自动挂起，`code tunnel` 用 GitHub 设备码登录后，沙箱以 `aca-sandbox-lab · Connected` 出现在 Environment 选择器里；进程列表里有 `code agent host` 与 `copilot-runtime --headless`，会话状态在沙箱的 `~/.copilot/session-state/`。沙箱里没有 `/dev/net` 目录，slirp4netns 拿不到 `/dev/net/tun`，见 [[harness-terminal-sandbox]]。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e7e5af35
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 aca-sandboxes `contrasts` harness-termi…→harness-terminal-sandbox `contrasts` ac…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 9829d003
