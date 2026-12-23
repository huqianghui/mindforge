---
title: "agent loop 不是什么——exploration policy/搜索编排不在现有 coding agent 的 harness 里"
id: agent-loop-architecture-c07
tags:
  - wiki
  - claim
---

### Claim: agent loop 不是什么——exploration policy/搜索编排不在现有 coding agent 的 harness 里
- **ID**：agent-loop-architecture-c07
- **关于**：[[agent-loop-architecture]]、[[agent-harness]]
- **来源**：[[2026-09-22-Dream-RSI]]
- **首次出现**：2026-09-22
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-22｜支持｜[[2026-09-22-Dream-RSI]]

> 给"agent loop 是什么"补边界：Claude Code/OpenCode 的 harness 是**单轨执行器**——提供 loop、session、context 压缩、记忆、权限、沙箱，不含并行候选、分支比较、预算分配；探索决策隐式混在 LLM 的"下一步做什么"里；plan mode 是权限门不是搜索。Dream-RSI 的 exploration policy 是在 coding agent 之外新加的编排层（两层结构：Policy Developer Agent 改 Discovery Agent 的"指挥方式"），使探索 explicit and programmable；日常对应物是 fan-out + pick-the-winner 的分发脚本。（论文初读，置信度留低）

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5aca9347
