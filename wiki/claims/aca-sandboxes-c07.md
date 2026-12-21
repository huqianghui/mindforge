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
- **关于关系**：[[aca-sandboxes]] `contrasts` [[harness-terminal-sandbox]]；[[harness-terminal-sandbox]] `contrasts` [[aca-sandboxes]]
- **来源**：[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 用自带 VS Code CLI 的 `azure-dev` 镜像，关掉自动挂起，`code tunnel` 用 GitHub 设备码登录后，沙箱以 `aca-sandbox-lab · Connected` 出现在 Environment 选择器里；进程列表里有 `code agent host` 与 `copilot-runtime --headless`，会话状态在沙箱的 `~/.copilot/session-state/`。沙箱里没有 `/dev/net` 目录，slirp4netns 拿不到 `/dev/net/tun`，见 [[harness-terminal-sandbox]]。
