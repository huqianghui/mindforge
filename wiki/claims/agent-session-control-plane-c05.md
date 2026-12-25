---
title: "自己写一个最小控制面只需四块——会话 API、状态库、runner、一个 harness 适配器；难的是贯穿所有组件的\"先落盘再执行、重启能接着做、结果不确定不盲目重放\""
id: agent-session-control-plane-c05
tags:
  - wiki
  - claim
---

### Claim: 自己写一个最小控制面只需四块——会话 API、状态库、runner、一个 harness 适配器；难的是贯穿所有组件的"先落盘再执行、重启能接着做、结果不确定不盲目重放"
- **ID**：agent-session-control-plane-c05
- **关于**：[[agent-session-control-plane]]、[[agent-harness]]
- **关于关系**：[[agent-session-control-plane]] `uses` [[agent-harness]]
- **来源**：[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **首次出现**：2026-11-10
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-10｜支持｜[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **复核**：2026-11-16 修订——依据：[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]（11-15 修订后的"最小控制面的四块"与"沙箱后端的两种接法"）、[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]

> 会话 API：建会话（带幂等键）、投递消息、按游标推事件流。状态库：会话、收件箱、事件、副作用意图、会话与沙箱绑定；单副本 SQLite 够，多副本换 PostgreSQL 加 lease。runner：领沙箱、放文件、跑一轮、快照、暂停、删除，重启续做。适配器先只支持一种 harness。沙箱后端不自己写，从两个里选：OpenSandbox 的领取、执行（execd）、文件、快照都是现成 API；agent-sandbox 只有领取与暂停（Suspended 留 PVC），沙箱镜像里要自己补一个执行守护进程，Durable 会话也要改成"要保留的文件放进 PVC"。应用定义可先用一个 YAML 写死。对账器、授权回调、渠道适配、子会话与配额等前面稳定后再补。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 46347724
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agent-session-control-plane `uses` agen…｜不变｜边 Claim 归位：论断说明 [[agent-session-control-plane]] `uses` [[agent-harness]]（2026-12-25 用户确认按预判写回）｜校验 d958fe65
