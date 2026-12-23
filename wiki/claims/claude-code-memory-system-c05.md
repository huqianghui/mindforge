---
title: "两家从不同方向得出同一分层——会过时、可被核对的事实放记忆，必须遵守的规则放进 git 里的指令文件；Dreaming 仓库定制是把\"记忆提权\"自动化"
id: claude-code-memory-system-c05
tags:
  - wiki
  - claim
---

### Claim: 两家从不同方向得出同一分层——会过时、可被核对的事实放记忆，必须遵守的规则放进 git 里的指令文件；Dreaming 仓库定制是把"记忆提权"自动化
- **ID**：claude-code-memory-system-c05
- **关于**：[[claude-code-memory-system]]
- **来源**：[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]

> Claude Code 一侧：auto memory 以"可能相关、酌情参考"的语气注入，写在里面的行为规则会被忽略，所以行为规则要提权到 CLAUDE.md 或 rules。Copilot 一侧：官方文档明说存储的事实经模型判断后才使用、citations 核对不是系统保证，需要稳定执行的用 custom instructions。Copilot Dreaming 分析历史会话后对 instructions / skills 开 PR，就是把"记忆提权到指令文件"自动化，门控是 PR 人审；本库的 memory-review 定期审查并手动提权，相当于手工版 Dreaming，门控是本人。通用的记忆核对、投票、过期机制见 [[agent-memory-lifecycle]]。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d42b9824
