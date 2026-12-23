---
title: "Terminal Multiplexers for AI"
created: "2026-04-13"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - tmux
  - cmux
  - terminal
  - remote
aliases:
  - "终端复用器"
  - "tmux"
  - "cmux"
related: []
---

# Terminal Multiplexers for AI

## 摘要

终端复用器（tmux、cmux）对 AI Agent 工作流至关重要。tmux 的核心价值是解耦终端会话与终端窗口，实现从任何设备（Mac、iPhone、iPad）通过 SSH 访问持久 Claude Code 会话。cmux = Ghostty + tmux 式会话管理 + AI Agent 集成层，是原生 macOS GUI 终端而非纯终端方案。2026-07 的 Orca（多 Agent 编排 IDE + Mobile 远程互动）把同一"会话与窗口解耦"范式推进到产品化：执行永远在 desktop/server，手机只是遥控器（指挥、审阅、提交），跨网靠 Tailscale 组网而非云中继。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[terminal-multiplexer-for-ai-c01]] tmux 解耦终端会话与窗口（0.5 · active）
- [[terminal-multiplexer-for-ai-c02]] Orca 遥控执行模型——手机是遥控器，执行永远在电脑（0.75 · active）
- [[terminal-multiplexer-for-ai-c03]] cmux 是 GUI 终端而非纯终端（0.75 · active）
- [[terminal-multiplexer-for-ai-c04]] cmux 的 CLI 与 Unix socket 同为可编程接口（0.75 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-04：Orca 使用笔记提供同范式新证据（遥控执行模型、Tailscale 跨网、worktree 隔离 + fan-out），页面由 stale 回填激活；tmux 解耦 Claim 同步激活，cmux 两条 Claim 无新证据维持 stale。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2

## 关联概念


## 来源日记

- [[tmux与Claude远程交互实践]] — tmux 实践
- [[cmux使用笔记]] — cmux 实践
- [[Orca使用笔记01：多Agent编排与远程互动]] — 遥控执行模型、Tailscale 跨网、worktree 隔离与 fan-out（2026-07-25）
