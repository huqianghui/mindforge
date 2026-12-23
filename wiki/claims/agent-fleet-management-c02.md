---
title: "选 fleet 方案时做一次\"换模型演练\"——业务 agent 的一次改全部只对经过网关的流量成立，自带登录的 coding agent 要靠统一启动入口注入指令"
id: agent-fleet-management-c02
tags:
  - wiki
  - claim
---

### Claim: 选 fleet 方案时做一次"换模型演练"——业务 agent 的一次改全部只对经过网关的流量成立，自带登录的 coding agent 要靠统一启动入口注入指令
- **ID**：agent-fleet-management-c02
- **关于**：[[agent-fleet-management]]
- **来源**：[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]

> 演练按"找出受影响的 agent → 改配置 → 灰度 → 观测 → 全量"走一遍，用来对照各家：AWS 在版本与灰度两步最顺手，但只能回答 AgentCore 上的 agent，整个 fleet 换模型要自己写脚本。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c7448c3d
