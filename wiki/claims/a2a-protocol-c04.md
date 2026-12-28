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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-20｜支持｜[[企业级A2A方案：从微服务治理到Agent互操作层]]
  - 官方文档｜2026-12-28｜支持｜[A2A Core Concepts](https://github.com/a2aproject/A2A/blob/main/docs/topics/key-concepts.md)｜Task 是带生命周期的有状态工作单元，用于跟踪长任务；远端 Agent 对客户端不透明
  - 官方文档｜2026-12-28｜支持｜[A2A Agent Discovery](https://github.com/a2aproject/A2A/blob/main/docs/topics/agent-discovery.md)｜规范不规定策展注册中心的标准 API，Agent Card 是单个 Agent 的自描述
  - 推断｜2026-12-28｜支持｜[A2A Specification 1.0](https://a2a-protocol.org/latest/specification/)｜规范未包含持久化执行、崩溃恢复的要求，只有消息幂等的可选约定，说明这一层要由 Runtime 与工作流引擎承担（规范沉默，属推断，非原文表述）
- **复核**：2026-12-28 确认——依据：[A2A Core Concepts](https://github.com/a2aproject/A2A/blob/main/docs/topics/key-concepts.md)、[A2A Agent Discovery](https://github.com/a2aproject/A2A/blob/main/docs/topics/agent-discovery.md)、[A2A Specification 1.0](https://a2a-protocol.org/latest/specification/)

> A2A 定义 Task 状态模型，但不负责持久化执行：Agent 崩溃后状态是否落库、能否恢复、哪些步骤可安全重试、副作用如何防重复，要由 Agent Runtime + Task Store + Temporal / Durable Functions / Camunda 解决——A2A 管交互契约，工作流引擎管持久化执行与恢复。同理，Registry 管能力与契约（一个 Agent 一张 Card），实例发现管运行实例与网络地址（一个 Agent 背后多个实例）。可观测性上也是两个时钟：Trace/Span 表达每次调用，Task ID 关联可能持续数分钟的生命周期，不能把整个 Task 当一个同步 Span。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 70a3e0f5
- 2026-12-27 19:31｜Loop⑥｜复核 （无）→2026-12-27 待定——依据：[A2A Protocol Specifi…｜不变｜待定：按官方规范与文档复核（2026-12-27）｜校验 aec7ed8c
- 2026-12-28 16:40｜/revalidate｜最近更新 2026-10-24→2026-12-28；时效类别 产品与服务→理论与方法；复核 2026-12-27 待定——依据：[A2A Protocol Specifi…→2026-12-28 确认——依据：[A2A Core Concepts](h…；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：这是边界划分的设计判断，不随产品版本过期；A2A 官方文档与规范与它相容——Task 是"有状态工作单元、用于跟踪长任务"，规范只给消息幂等（messageId 去重为 MAY）与推送配置，不含持久化执行/崩溃恢复；官方明说规范不规定策展注册中心的标准 API，Agent Card 是一个 Agent 一张。｜校验 b3612e21
