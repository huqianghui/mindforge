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
- **置信度**：0.7
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：本轮未核实 .specify/feature.json 与 taskstoissues 的当前行为

> spec-kit 用 `.specify/feature.json` 记录当前 active feature，所有命令隐式作用于它——单 Agent 单 Feature 假设。并行开发的官方姿势是一个 Feature 对应一个 Branch + Worktree + Agent Session，taskstoissues 把 tasks 转成 GitHub Issues 形成多 Agent Work Queue。
