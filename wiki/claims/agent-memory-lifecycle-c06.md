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
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
  - 推断｜2026-11-03｜支持｜[[Harness实践：从Memory失效到记忆治理]]

> Copilot Memory + Dreaming：存 GitHub 后端、仓库事实团队共享、citations + 投票校验、90 天未强化过期、Dreaming 开 PR 提权，但票数与内部字段不可见、无 diff。Claude Code auto memory：本机文件、按项目个人、无系统校验、无自动过期、可读可 diff。本库的记忆治理（memory-review + 提权）：本机文件 + 进 git 的规则文件，agent 写人审，定期人工审查时删除，全部可 diff。两边各有对方做不到的：Copilot 胜在共享与遗忘，文件方案胜在可见与可回滚。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4b70912f
