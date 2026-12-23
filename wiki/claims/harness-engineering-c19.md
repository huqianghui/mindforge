---
title: "Agentic Engineering 是学科，Harness Engineering 是其中\"怎么控制 agent\"的技术方法；harness 不是 agent、prompt 或 workflow，而是持续回答五个问题的系统"
id: harness-engineering-c19
tags:
  - wiki
  - claim
---

### Claim: Agentic Engineering 是学科，Harness Engineering 是其中"怎么控制 agent"的技术方法；harness 不是 agent、prompt 或 workflow，而是持续回答五个问题的系统
- **ID**：harness-engineering-c19
- **关于**：[[harness-engineering]]、[[agent-harness]]
- **关于关系**：[[agent-harness]] `grounds` [[harness-engineering]]
- **来源**：[[Agentic-Engineering：质量与成本一体化]]
- **首次出现**：2026-05-31
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-31｜支持｜[[Agentic-Engineering：质量与成本一体化]]

> 学科层面分三块：Harness Engineering 管 HOW（上下文管理、工具编排、评估循环、安全护栏），FinOps 管 WHO（可见性与归因、预算与策略、持续运营，见 [[cost-per-task]]），质量工程管 WHAT（任务成功率、级联失败防护、上下文腐化防治）。出发点是模型能力已经跨过门槛，挑战从"让模型更强"转向"让系统更稳"：单步 95% 准确、20 步级联只剩 36%，各家模型能力差距缩小后差异来自编排、记忆和工具使用。harness 要持续回答的五个问题：任务怎么定义（Spec、Plan），状态怎么保存（制品、文件），上下文怎么控制（增量、重置），谁来判断好坏（评估、评审 agent），跑偏后怎么修（反馈回写到 Spec 或规则）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 227007a1
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→agent-harness `grounds` harness-enginee…｜不变｜补「关于关系」：这条 Claim 说明了 agent-harness grounds harness-engineering｜校验 58805264
