---
title: "自建 agent fleet 时，选身份的代码、token broker 和 blueprint 数量都是安全边界——选身份只信运行时自己的键、token broker 与不可信代码隔离、按 agent 授权由运行时做"
id: agent-fleet-management-c03
tags:
  - wiki
  - claim
---

### Claim: 自建 agent fleet 时，选身份的代码、token broker 和 blueprint 数量都是安全边界——选身份只信运行时自己的键、token broker 与不可信代码隔离、按 agent 授权由运行时做
- **ID**：agent-fleet-management-c03
- **关于**：[[agent-fleet-management]]
- **来源**：[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]

> Entra 语境里的窄义 fleet 就是 multi-instance blueprint 派生的一批 Agent ID；`access_agent` scope 全 fleet 共用 audience，所以"哪个 agent 能动哪个资源"必须由运行时判断。blueprint 泄露会波及它派生的全部子身份，这也是 blueprint 按信任边界拆的原因（见 [[entra-agent-id]]）。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 10778e89
