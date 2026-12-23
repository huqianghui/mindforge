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
- **最近核实**：2026-11-03
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
  - 官方文档｜2026-11-03｜支持｜[About GitHub Copilot Dreaming](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-dreaming)

> Copilot Dreaming 三类 dream：个人记忆整理（直接改个人记忆，不碰个人 instruction / skill 文件）、仓库定制（直接改仓库记忆 + 对 instructions / skills 开 PR，合并前不生效；读取范围包括 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`）、code review 定制（只学已合并 PR 上被接受的反馈，内部更新、不落仓库文件）。前提是 session syncing——本地 CLI 与 app 会话要上传到 GitHub，合规评审要单独拎出。关掉 Dreaming 不撤销已做改动、不恢复被删记忆、不关闭已开 PR，没有"撤销本次运行"；真正可回滚的只有走 PR 的那一路，因为它在 git 里。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f0ed0a09
