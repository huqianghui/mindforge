---
title: "会话的数据模型全部要自己设计——会话绑定、消息与轮次、带序号的更新流、状态机与副作用三态、回收墓碑、渠道映射；消息层可以建在状态库里，也可以交给外部会话队列"
id: agent-session-control-plane-c12
tags:
  - wiki
  - claim
---

### Claim: 会话的数据模型全部要自己设计——会话绑定、消息与轮次、带序号的更新流、状态机与副作用三态、回收墓碑、渠道映射；消息层可以建在状态库里，也可以交给外部会话队列
- **ID**：agent-session-control-plane-c12
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列05：会话生命周期与回收]]、[[AKS-Agent-Runtime系列06：会话管理与高可用]]
- **首次出现**：2026-11-15
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列06：会话管理与高可用]]
  - 官方文档｜2026-12-28｜支持｜[kubernetes-sigs/agent-sandbox README](https://github.com/kubernetes-sigs/agent-sandbox)｜提供 Sandbox、SandboxTemplate、SandboxClaim、SandboxWarmPool，管生命周期、定时删除、暂停与恢复；无会话、轮次、消息概念
  - 官方文档｜2026-12-28｜支持｜[OpenSandbox README](https://github.com/opensandbox-group/OpenSandbox)｜生命周期 API + execd 执行面 + 预热池、快照、自动暂停；无会话层。正文里的表结构来自非公开参考实现，未核
- **复核**：2026-12-28 确认——依据：[kubernetes-sigs/agent-sandbox README](https://github.com/kubernetes-sigs/agent-sandbox)、[OpenSandbox README](https://github.com/opensandbox-group/OpenSandbox)

> 参考实现的状态库（SQLite）里几十张表：会话 ↔ 应用 revision ↔ 沙箱 ID ↔ 第几代沙箱；收件箱（带序号）、每轮条目、带来源事件指纹的更新流、遥测；会话状态 + 版本 + 下次唤醒时间与变更日志；副作用意图记"待执行 / 可能已发出 / 已完成"三态，重启后核对"可能已发出"；回收墓碑、待清理 checkpoint；Teams 线程与定时任务映射，各带领取令牌防同一外部消息处理两次。消息层两种：收件箱在状态库（单调度者、重启有空窗）；或 Service Bus 会话队列（按 session_id 分组、按序、只给一个副本，配合数据库 lease）。元数据（应用定义、运行时类、批准）声明式存 etcd，controller 解析成不可变 revision，不在热路径上。Kubernetes、AKS、社区项目都只提供到"沙箱"为止。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9df80504
- 2026-12-28 14:48｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[kubernetes-sigs/agen…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：agent-sandbox 与 OpenSandbox 都只提供到沙箱生命周期，没有会话、轮次与消息层，支持"要自己设计"；具体表结构来自非公开参考实现｜校验 026142c5
