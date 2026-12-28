---
title: "记忆方案的取舍在\"团队共享 + 自动遗忘\"与\"可见 + 可回滚\"之间——后端记忆不可 diff，文件记忆没有自动过期"
id: agent-memory-lifecycle-c06
tags:
  - wiki
  - claim
---

### Claim: 记忆方案的取舍在"团队共享 + 自动遗忘"与"可见 + 可回滚"之间——后端记忆不可 diff，文件记忆没有自动过期
- **ID**：agent-memory-lifecycle-c06
- **关于**：[[agent-memory-lifecycle]]
- **来源**：[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]、[[Harness实践：从Memory失效到记忆治理]]
- **首次出现**：2026-11-03
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
  - 推断｜2026-11-03｜支持｜[[Harness实践：从Memory失效到记忆治理]]
  - 官方文档｜2026-12-28｜支持｜[About GitHub Copilot Memory](https://docs.github.com/en/copilot/concepts/agents/copilot-memory)｜默认 90 天未强化过期（7 到 180 天可配）、使用前核对 citations、内部投票
  - 官方文档｜2026-12-28｜限定｜[About GitHub Copilot Dreaming](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-dreaming)｜公开预览；记忆自动增删改无逐条审批，仅签入的指令与 skill 走 PR
  - 官方文档｜2026-12-28｜支持｜[How Claude remembers your project](https://code.claude.com/docs/en/memory.md)｜auto memory 为本机 markdown、不自动过期，仅记录 modified 时间戳
- **复核**：2026-12-28 修订——依据：[About GitHub Copilot Memory](https://docs.github.com/en/copilot/concepts/agents/copilot-memory)、[About GitHub Copilot Dreaming](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-dreaming)、[How Claude remembers your project](https://code.claude.com/docs/en/memory.md)

> Copilot Memory + Dreaming：存 GitHub 后端、仓库事实团队共享、citations + 投票校验、默认 90 天未强化过期（可配 7 到 180 天）；Dreaming（公开预览）对记忆本身自动增删改、无逐条审批，只有签入的指令与 skill 才开 PR 由人合并；票数与内部字段不可见、记忆无 diff。Claude Code auto memory：本机文件、按 git 仓库划分（各 worktree 共用）、无系统校验、无自动过期（只记录写入时间戳 modified）、可读可 diff。本库的记忆治理（memory-review + 提权）：本机文件 + 进 git 的规则文件，agent 写人审，定期人工审查时删除，全部可 diff。两边各有对方做不到的：Copilot 胜在共享与遗忘，文件方案胜在可见与可回滚。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4b70912f
- 2026-12-28 16:57｜/revalidate｜最近更新 2026-11-04→2026-12-28；复核 （无）→2026-12-28 修订——依据：[About GitHub Copilot…；新增证据 官方文档/支持、官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：两边的核心事实都核到（Copilot 默认 90 天未强化过期、citations 加投票、Dreaming 仅对签入的指令与 skill 开 PR；Claude Code auto memory 本机 markdown、无自动过期），但 Dreaming 对记忆本身是自动增删改、不经逐条审批，原文"Dreaming 开 PR 提权"只对签入的指令和 skill 成立；过期天数现可在 7 到 180 天配置。｜校验 11a12237
