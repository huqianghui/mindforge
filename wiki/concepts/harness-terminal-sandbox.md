---
title: "Harness Terminal Sandbox"
created: "2026-11-29"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - sandbox
  - agent-harness
  - vscode
  - security
aliases:
  - "终端沙箱"
  - "Sandboxing for terminal"
  - "agent sandboxing"
  - "harness 自带的沙箱"
related:
  - "[[agent-harness]]"
  - "[[agent-sandbox]]"
  - "[[aca-sandboxes]]"
  - "[[kata-containers]]"
---

# Harness Terminal Sandbox（终端沙箱）

## 摘要

harness 自带的终端沙箱，是离 agent 最近的一层限制：跑在 agent 所在的那台机器上，agent 每执行一条终端命令，harness 都用操作系统机制给它套上读写路径与网络访问的限制，命令启动的子进程一并受限。VS Code 里叫 Sandboxing for terminal（作用于 Copilot harness），Claude Code、Codex 各有自己的沙箱与权限配置。

它不是虚拟机，被限制的命令仍以用户自己的账号运行。和 VM 级的 agent 沙箱（Kata、ACA microVM）管的是不同的事：它防 agent 的命令乱碰本机，VM 沙箱防不可信代码逃出一整台机器。两者叠在一起时有明确的取舍规则。

## Claims

### Claim: 终端沙箱是策略级限制、不是虚拟机——只管终端命令及其子进程，默认不拦出站网络；权限级别与沙箱互相独立，Allow all 不会关掉已开启的沙箱
- **ID**：harness-terminal-sandbox-c01
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 依据 VS Code 的 agent sandboxing 文档：它不是 VM、不是用户账号边界，也不替代终端安全软件；不覆盖 agent 的每个工具；保存某条命令的批准不会让只读目录变可写；出站要另外配置。各 harness 各管各的，VS Code 文档提醒不要把某个权限模式当成"命令已经在沙箱里"的证明。

### Claim: Linux 上依赖 bubblewrap、slirp4netns、util-linux、iptables，网络隔离要 /dev/net/tun；依赖缺失时命令直接失败，不会静默在沙箱外运行
- **ID**：harness-terminal-sandbox-c02
- **来源**：[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 文档给 Dev Container 列出的 Docker 参数里专门有 `--device /dev/net/tun`；macOS 15 以上不需要额外的包。实测在 ACA microVM 里 bubblewrap 已装，但没有 `/dev/net` 目录，agent 修完代码后的复测报 `/dev/net/tun` 不可用；关掉开关后 3 个测试全部通过。

### Claim: 叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整个住进自己的云沙箱时再开是沙箱套沙箱，应关掉，由 VM 边界和出站策略来管
- **ID**：harness-terminal-sandbox-c03
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 本机跑时，被送去云沙箱的只是部分命令，agent 其余动作只能靠终端沙箱与权限管——系列 12 里必须额外禁止 agent 在本机跑 python，正因为 skill 只教它用沙箱、不阻止它本地执行。住进 ACA 后关掉终端沙箱的前提是出站策略真的配了，ACA 默认出站不限制。

## 冲突与演进

暂无。

## 关联概念

- [[agent-harness]] — `part-of` harness 自带的执行约束
- [[agent-sandbox]] — `contrasts` 本机上的策略级限制 vs VM 级边界
- [[kata-containers]] — `contrasts` 不是虚拟机
- [[aca-sandboxes]] — `contrasts` 在 microVM 里套一层会起不来

## 来源日记

- [[Agent基础设施系列15：几种沙箱的区分]] — 四种沙箱的定位与叠加规则
- [[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]] — 在 ACA 里缺 /dev/net/tun 的实测与原因
- [[Agent基础设施系列12：本地coding-agent调用ACA沙箱]] — 本地 agent 必须另外禁止本机执行
