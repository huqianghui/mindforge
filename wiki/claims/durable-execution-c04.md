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
- **最近更新**：2026-11-14
- **置信度**：0.75
- **状态**：active

> 参考实现启动时先把状态库里所有做到一半的事标成中断、再逐个核对——这等于假定"我重启了，所以没有别人在做"。多跑一个副本，新起来的那个会把另一个正在跑的工作全部打断。改法是每条副作用意图都带上写入它时的 fencing token，接管只针对 lease 已过期的会话；token 机制与"挡写入不挡执行"的边界见 [[agent-session-control-plane]]。
