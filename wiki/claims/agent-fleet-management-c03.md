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
- **置信度**：0.6
- **状态**：active

> Entra 语境里的窄义 fleet 就是 multi-instance blueprint 派生的一批 Agent ID；`access_agent` scope 全 fleet 共用 audience，所以"哪个 agent 能动哪个资源"必须由运行时判断。blueprint 泄露会波及它派生的全部子身份，这也是 blueprint 按信任边界拆的原因（见 [[entra-agent-id]]）。
