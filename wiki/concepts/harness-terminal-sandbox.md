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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[harness-terminal-sandbox-c01]] 终端沙箱是策略级限制、不是虚拟机——只管终端命令及其子进程，默认不拦出站网络；权限级别与沙箱互相独立，Allow all 不会关掉已开启的沙箱（可用 · active）
- [[harness-terminal-sandbox-c02]] Linux 上依赖 bubblewrap、slirp4netns、util-linux、iptables，网络隔离要 /dev/net/tun；依赖缺失时命令直接失败，不会静默在沙箱外运行（已验证 · active）
- [[harness-terminal-sandbox-c03]] 叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整个住进自己的云沙箱时终端沙箱可关可留，关的前提是 VM 边界与出站策略到位（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[aca-sandboxes-c07]] 沙箱里可以跑 code tunnel，把这台 microVM 接进 VS Code Agents window 当远程主机；但 harness 的终端沙箱在里面因缺 /dev/net/tun 起不来，要关掉（已验证 · active）
- [[agent-sandbox-c24]] coding agent 身边同时有四种"沙箱"，墙的位置与归属完全不同、彼此不替代——harness 终端沙箱（本机策略级）、桌面应用内置 VM、厂商托管的云端沙箱、自己掌控的云上沙箱（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[aca-sandboxes]]：[[aca-sandboxes-c07]]
- 本页 `contrasts` [[agent-sandbox]]：[[agent-sandbox-c24]]
- 本页 `part-of` [[agent-harness]]：[[agent-sandbox-c24]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 2 条：确认 1（c01）、修订 1（c03）
暂无。

## 关联概念

- [[agent-harness]] — `part-of` harness 自带的终端沙箱：本机上的策略级执行约束
- [[agent-sandbox]] — `contrasts` 本机上的策略级限制 vs VM 级边界
- [[aca-sandboxes]] — `contrasts` 在 microVM 里套一层会起不来

## 来源日记

- [[Agent基础设施系列15：几种沙箱的区分]] — 四种沙箱的定位与叠加规则
- [[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]] — 在 ACA 里缺 /dev/net/tun 的实测与原因
- [[Agent基础设施系列12：本地coding-agent调用ACA沙箱]] — 本地 agent 必须另外禁止本机执行

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 harness-terminal-sandbox `part-of` agent-harness｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 d1b73c44
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[harness-terminal-sandbox]] `contrasts` [[kata-containers]]｜—｜批准关系 [[harness-terminal-sandbox]] `contrasts` [[kata-containers]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d1b73c44
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 harness-terminal-sandbox `contrasts` kata-containers｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 cba8de9a
