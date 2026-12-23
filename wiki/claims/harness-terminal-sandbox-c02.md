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
- **最近核实**：2026-11-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-28｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]｜步骤：Linux 上启用终端沙箱，缺 bubblewrap / slirp4netns / util-linux 时报错，装上后可用

> 文档给 Dev Container 列出的 Docker 参数里专门有 `--device /dev/net/tun`；macOS 15 以上不需要额外的包。实测在 ACA microVM 里 bubblewrap 已装，但没有 `/dev/net` 目录，agent 修完代码后的复测报 `/dev/net/tun` 不可用；关掉开关后 3 个测试全部通过。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 886ca44e
