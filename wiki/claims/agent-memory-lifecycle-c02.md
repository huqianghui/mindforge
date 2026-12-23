---
title: "记忆按\"对谁成立\"分类而不是按\"谁说的\"——仓库事实团队共享、个人偏好跟人走，两者的 citations 指向不同"
id: agent-memory-lifecycle-c02
tags:
  - wiki
  - claim
---

### Claim: 记忆按"对谁成立"分类而不是按"谁说的"——仓库事实团队共享、个人偏好跟人走，两者的 citations 指向不同
- **ID**：agent-memory-lifecycle-c02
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
  - 官方文档｜2026-11-03｜支持｜[About GitHub Copilot Memory](https://docs.github.com/en/copilot/concepts/agents/copilot-memory)

> 仓库事实（"单测用 Vitest""支付模块必须走 BillingGateway"）的 citations 指向代码位置，对有读权限的协作者共享，只在有写权限的人工作时产生；个人偏好（"改代码前先解释"）的 citations 可能是用户原话，跨仓库生效。意图不清时反问作用域而不是猜。隔离边界：仓库事实不在组织内跨仓库共享、fork 不带走；code review 与 agentic autofix **只用仓库事实、从不用个人偏好**，个人习惯影响不了别人 PR 的审查。团队共享是单机记忆方案做不到的部分——一个人踩过的坑在整个团队的 agent 里生效。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5b106276
