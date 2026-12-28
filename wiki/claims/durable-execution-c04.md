---
title: "启动时的\"围栏\"只在单主时安全——多副本下要改成按 lease 判断，只接管 lease 已过期的会话"
id: durable-execution-c04
tags:
  - wiki
  - claim
---

### Claim: 启动时的"围栏"只在单主时安全——多副本下要改成按 lease 判断，只接管 lease 已过期的会话
- **ID**：durable-execution-c04
- **关于**：[[durable-execution]]
- **来源**：[[AKS-Agent-Runtime系列06：会话管理与高可用]]
- **首次出现**：2026-11-13
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列06：会话管理与高可用]]
  - 官方文档｜2026-12-28｜支持｜[Leases（Kubernetes）](https://kubernetes.io/docs/concepts/architecture/leases/)｜用 Lease 保证同一时刻只有一个实例工作，其它实例待命；对应"只接管 lease 已过期的会话"
  - 官方文档｜2026-12-28｜支持｜[Activity Definition（Temporal）](https://docs.temporal.io/activity-definition)｜Activity 可能被重试而重复执行，需幂等；说明"挡写入、不挡执行"的边界合理
  - 第三方文章｜2026-12-28｜支持｜[How to do distributed locking（Kleppmann）](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)｜you need to include a fencing token with every write request to the storage service——对应正文"每条副作用意图都带 fencing token"
- **复核**：2026-12-28 确认——依据：[Leases（Kubernetes）](https://kubernetes.io/docs/concepts/architecture/leases/)、[Activity Definition（Temporal）](https://docs.temporal.io/activity-definition)、[How to do distributed locking（Kleppmann）](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)

> 参考实现启动时先把状态库里所有做到一半的事标成中断、再逐个核对——这等于假定"我重启了，所以没有别人在做"。多跑一个副本，新起来的那个会把另一个正在跑的工作全部打断。改法是每条副作用意图都带上写入它时的 fencing token，接管只针对 lease 已过期的会话；token 机制与"挡写入不挡执行"的边界见 [[agent-session-control-plane]]。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 72bd4c8f
- 2026-12-28 15:39｜/revalidate｜最近更新 2026-11-14→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[Leases（Kubernetes）](…；新增证据 官方文档/支持、官方文档/支持、第三方文章/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：这是分布式系统的通用设计推理（fencing token + lease），不随产品版本变；Kleppmann 与 Kubernetes Lease 文档都支持"接管靠 lease 过期，写入带 token 挡旧主"。"参考实现启动时把做到一半的事全标成中断"的描述属对非公开实现的读码，未外部核。｜校验 cfd2a2cc
