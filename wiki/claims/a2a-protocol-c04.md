---
title: "A2A Task 不是工作流引擎，Agent Registry 不是服务实例发现——两组最容易混的边界"
id: a2a-protocol-c04
tags:
  - wiki
  - claim
---

### Claim: A2A Task 不是工作流引擎，Agent Registry 不是服务实例发现——两组最容易混的边界
- **ID**：a2a-protocol-c04
- **关于**：[[a2a-protocol]]、[[agent-registry]]
- **来源**：[[企业级A2A方案：从微服务治理到Agent互操作层]]
- **首次出现**：2026-10-20
- **最近更新**：2026-10-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[企业级A2A方案：从微服务治理到Agent互操作层]]

> A2A 定义 Task 状态模型，但不负责持久化执行：Agent 崩溃后状态是否落库、能否恢复、哪些步骤可安全重试、副作用如何防重复，要由 Agent Runtime + Task Store + Temporal / Durable Functions / Camunda 解决——A2A 管交互契约，工作流引擎管持久化执行与恢复。同理，Registry 管能力与契约（一个 Agent 一张 Card），实例发现管运行实例与网络地址（一个 Agent 背后多个实例）。可观测性上也是两个时钟：Trace/Span 表达每次调用，Task ID 关联可能持续数分钟的生命周期，不能把整个 Task 当一个同步 Span。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 70a3e0f5
