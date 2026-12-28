---
title: "多副本控制面要分开管两件事——谁收消息交给会话队列，谁能写结果交给数据库 lease + fencing token；队列挡不住卡住又醒来的旧主接着写"
id: agent-session-control-plane-c07
tags:
  - wiki
  - claim
---

### Claim: 多副本控制面要分开管两件事——谁收消息交给会话队列，谁能写结果交给数据库 lease + fencing token；队列挡不住卡住又醒来的旧主接着写
- **ID**：agent-session-control-plane-c07
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列06：会话管理与高可用]]
- **首次出现**：2026-11-13
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列06：会话管理与高可用]]
  - 官方文档｜2026-12-28｜支持｜[Azure Service Bus message sessions](https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-sessions)｜原句：Only one receiver can have a lock on a session；消息按序投递、可续锁，Treat the session lock like an exclusive lock on a file
  - 第三方文章｜2026-12-28｜支持｜[How to do distributed locking（Martin Kleppmann）](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)｜原句：you need to include a fencing token with every write request to the storage service；token 是递增的数，防进程暂停后醒来的旧持有者
- **复核**：2026-12-28 确认——依据：[Azure Service Bus message sessions](https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-sessions)、[How to do distributed locking（Martin Kleppmann）](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)

> 参考实现单副本 + SQLite、Deployment 用 `Recreate`，因为没有分布式 lease，启动"围栏"会把库里所有做到一半的事标成中断——只在确定自己是唯一主时才安全。三副本验证：Service Bus 会话队列按 session_id 同一时刻只交给一个接收者且按序（会话锁 30 秒、处理中续锁）；拿到锁后再抢 PostgreSQL lease（10 秒、每秒续），每抢到一次 token 加一；写结果是唯一带条件的一步（token 与序号都对才更新），写成功才确认消息，顺序反过来崩在中间会丢一轮。接管时长由故障类型决定：优雅退出 0.1 秒、进程被杀约 15 秒（会话锁 4 秒就放，等 lease）、进程卡住 32~35 秒（连接还在，等会话锁超时）；会话锁超时比 lease 短时新主还得再等 lease。混沌测试 12 会话 × 6 轮、随机硬杀 3 次，72 轮无丢失无重复无乱序（`--grace-period=0 --force` 下 kubelet 仍先发 SIGTERM，前两次其实是优雅退出）。落到真实控制面：会话表加 owner / token / lease_until，入口消息统一走会话队列，启动围栏改为只接管 lease 已过期的会话，terminationGracePeriod 按 harness 单轮时长设。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cbb0d85d
- 2026-12-28 14:48｜/revalidate｜最近更新 2026-11-14→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 确认——依据：[Azure Service Bus me…；新增证据 官方文档/支持、第三方文章/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Service Bus 会话独占锁与按序投递、fencing token 的原理由官方文档与 Kleppmann 原文支持；核心是自己的混沌测试，改为实测经验类｜校验 f79fc4f8
