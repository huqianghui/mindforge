---
title: "Active Feature 是隐式状态，Feature=Branch=Worktree=Agent Session"
id: spec-kit-c04
tags:
  - wiki
  - claim
---

### Claim: Active Feature 是隐式状态，Feature=Branch=Worktree=Agent Session
- **ID**：spec-kit-c04
- **关于**：[[spec-kit]]
- **来源**：[[Spec-Kit系列01：整体认识]]
- **首次出现**：2026-07-20
- **最近更新**：2026-07-21
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-20｜支持｜[[Spec-Kit系列01：整体认识]]
- **复核**：2026-11-07 待定——依据：本轮未核实 .specify/feature.json 与 taskstoissues 的当前行为

> spec-kit 用 `.specify/feature.json` 记录当前 active feature，所有命令隐式作用于它——单 Agent 单 Feature 假设。并行开发的官方姿势是一个 Feature 对应一个 Branch + Worktree + Agent Session，taskstoissues 把 tasks 转成 GitHub Issues 形成多 Agent Work Queue。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ede8b9a7
