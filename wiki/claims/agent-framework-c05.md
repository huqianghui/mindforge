---
title: "一个项目可以横跨两层——Dapr Agents 是 framework，Dapr sidecar 与 workflow 引擎是 runtime；判断归属要按能力拆开看，不按项目名"
id: agent-framework-c05
tags:
  - wiki
  - claim
---

### Claim: 一个项目可以横跨两层——Dapr Agents 是 framework，Dapr sidecar 与 workflow 引擎是 runtime；判断归属要按能力拆开看，不按项目名
- **ID**：agent-framework-c05
- **关于**：[[agent-framework]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]

> 开源项目常同时声称自己是 framework、runtime 甚至 platform。Dapr 是典型：Dapr Agents（DurableAgent）是写 agent 的 Python 框架；sidecar 与 Workflow 引擎（virtual actor 上的持久执行、30 多种 state store、pub/sub、重试熔断、SPIFFE 服务身份）是 runtime。反过来，已用 LangGraph 或 Microsoft Agent Framework 写好的 agent 不想换框架，也能经 Diagrid 的集成单独接上 Dapr 的持久执行——framework 与持久执行设施可以分开选。持久执行的故障语义见 [[durable-execution]]。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f97c8f04
