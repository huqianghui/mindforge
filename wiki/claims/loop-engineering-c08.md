---
title: "外循环已收敛成成熟落地栈，五团队独立得出\"瓶颈是基础设施，不是智能\""
id: loop-engineering-c08
tags:
  - wiki
  - claim
---

### Claim: 外循环已收敛成成熟落地栈，五团队独立得出"瓶颈是基础设施，不是智能"
- **ID**：loop-engineering-c08
- **关于**：[[loop-engineering]]
- **来源**：[[Loop-Engineering系列01：概念澄清]]
- **首次出现**：2026-06-15
- **最近更新**：2026-06-15
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> OpenAI、Anthropic、Geoffrey Huntley、Horthy、Vasilopoulos 五个独立团队收敛到同一发现。三层框架栈：单任务自治内核（Ralph / Codex `/goal` / Claude Code headless）、并行编排器（Conductor/Crystal/Claude Squad，worktree 隔离）、高吞吐 swarm 引擎（Gas Town + Beads）。四根支柱：Context 架构（分层渐进披露）、Agent 专精（scoped + maker/checker 分离）、持久记忆（文件系统而非对话历史）、结构化执行（research→plan→execute→verify）。Cobus Greyling 的 7 个 playbook（PR Babysitter、Daily Triage、CI Sweeper 等）是窄范围外循环——窄不等于矮，它们仍替换掉了那个手动盯 PR/扫依赖的人。
