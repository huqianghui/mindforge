---
title: "管理员也作为一个 agent 运行，但权限由平台在 agent 之外收窄——没有 exec 例外、不能读写 Secret、改不了自己的登录元数据，针对它的准入 webhook 都是 fail-closed"
id: resident-vs-session-agent-runtime-c05
tags:
  - wiki
  - claim
---

### Claim: 管理员也作为一个 agent 运行，但权限由平台在 agent 之外收窄——没有 exec 例外、不能读写 Secret、改不了自己的登录元数据，针对它的准入 webhook 都是 fail-closed
- **ID**：resident-vs-session-agent-runtime-c05
- **关于**：[[resident-vs-session-agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]
- **首次出现**：2026-11-17
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]

> 平台装好后 Operator 自动起一个 Hermes 实例做运维，带一组运维 skills，负责诊断和管理同一 Operator 下的所有普通实例；对其他平台 namespace 只有可选的只读诊断。与"记忆不授予权限"同一思路：agent 再能干，权限边界也由平台划定，不靠 agent 自觉。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b058791a
