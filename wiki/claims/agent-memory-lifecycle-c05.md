---
title: "会话中的在线强化与会话外的离线整理是两个回路——离线整理改上下文不改权重，关掉不等于回滚"
id: agent-memory-lifecycle-c05
tags:
  - wiki
  - claim
---

### Claim: 会话中的在线强化与会话外的离线整理是两个回路——离线整理改上下文不改权重，关掉不等于回滚
- **ID**：agent-memory-lifecycle-c05
- **关于**：[[agent-memory-lifecycle]]
- **来源**：[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-04
- **置信度**：0.7
- **状态**：active

> Copilot Dreaming 三类 dream：个人记忆整理（直接改个人记忆，不碰个人 instruction / skill 文件）、仓库定制（直接改仓库记忆 + 对 instructions / skills 开 PR，合并前不生效；读取范围包括 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`）、code review 定制（只学已合并 PR 上被接受的反馈，内部更新、不落仓库文件）。前提是 session syncing——本地 CLI 与 app 会话要上传到 GitHub，合规评审要单独拎出。关掉 Dreaming 不撤销已做改动、不恢复被删记忆、不关闭已开 PR，没有"撤销本次运行"；真正可回滚的只有走 PR 的那一路，因为它在 git 里。
