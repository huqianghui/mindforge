---
title: "Linux 上依赖 bubblewrap、slirp4netns、util-linux、iptables，网络隔离要 /dev/net/tun；依赖缺失时命令直接失败，不会静默在沙箱外运行"
id: harness-terminal-sandbox-c02
tags:
  - wiki
  - claim
---

### Claim: Linux 上依赖 bubblewrap、slirp4netns、util-linux、iptables，网络隔离要 /dev/net/tun；依赖缺失时命令直接失败，不会静默在沙箱外运行
- **ID**：harness-terminal-sandbox-c02
- **关于**：[[harness-terminal-sandbox]]
- **来源**：[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 文档给 Dev Container 列出的 Docker 参数里专门有 `--device /dev/net/tun`；macOS 15 以上不需要额外的包。实测在 ACA microVM 里 bubblewrap 已装，但没有 `/dev/net` 目录，agent 修完代码后的复测报 `/dev/net/tun` 不可用；关掉开关后 3 个测试全部通过。
