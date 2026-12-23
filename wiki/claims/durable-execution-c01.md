---
title: "持久执行是 Runtime 的独立一维——每步状态写外部存储、崩溃后断点重放；framework checkpoint 只解决能存能读，故障检测、自动重放、多副本调度要 runtime 提供"
id: durable-execution-c01
tags:
  - wiki
  - claim
---

### Claim: 持久执行是 Runtime 的独立一维——每步状态写外部存储、崩溃后断点重放；framework checkpoint 只解决能存能读，故障检测、自动重放、多副本调度要 runtime 提供
- **ID**：durable-execution-c01
- **关于**：[[durable-execution]]、[[agent-infra-three-layers]]
- **关于关系**：[[durable-execution]] `part-of` [[agent-infra-three-layers]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]、[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
  - 推断｜2026-11-02｜支持｜[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> Dapr Workflow 每步写 state store、断点重放；它与隔离强度无关，是 [[agent-infra-three-layers]] Runtime 层四个子层之一。agent 会话控制面里的形态：每走一步先把"新状态 + 接下来要执行的副作用"（领沙箱、启动 harness、做快照）写进数据库，再由后台 runner 执行；runner 重启后先把上次没做完的副作用做完。按需叠加——只有长任务、跨审批流程才上持久执行，几秒结束的问答型 agent 用 framework checkpoint 足够。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 997b8c1c
