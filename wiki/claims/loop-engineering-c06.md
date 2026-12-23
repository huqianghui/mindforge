---
title: "cron job 与 dynamic workflow 是两根正交的轴——WHEN vs HOW"
id: loop-engineering-c06
tags:
  - wiki
  - claim
---

### Claim: cron job 与 dynamic workflow 是两根正交的轴——WHEN vs HOW
- **ID**：loop-engineering-c06
- **关于**：[[loop-engineering]]
- **来源**：[[Loop-Engineering系列01：概念澄清]]
- **首次出现**：2026-06-15
- **最近更新**：2026-06-15
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-15｜支持｜[[Loop-Engineering系列01：概念澄清]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> cron job 管 WHEN（何时触发，触发/调度轴，人预先写死的确定性调度，对应 Anthropic 的 workflow 分类）；dynamic workflow 管 HOW（如何决策执行，控制流轴，模型运行时决定，对应 agent 分类）。一句话：cron 决定"什么时候醒"，dynamic workflow 决定"醒了之后怎么干"。外循环两者都需要——光有 cron 没 workflow，醒了不知道干嘛；光有 workflow 没 cron，没人按开始。cron + dynamic workflow 就是一个最小可用外循环（MVP），框架（Conductor/Gas Town）省的只是 worktree 隔离、state 持久化、并行调度、diff 审查这几件脏活。

## 修改记录

- 2026-12-23 12:15｜迁移（第 7 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6e7ca660
