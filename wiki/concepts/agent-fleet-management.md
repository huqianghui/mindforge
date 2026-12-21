---
title: "Agent Fleet Management"
created: "2026-11-29"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - agent-platform
  - agent-fleet-management
  - governance
aliases:
  - "Agent 舰队管理"
  - "agent fleet"
  - "跨平台 agent 运营"
related:
  - "[[agent-platform]]"
  - "[[entra-agent-id]]"
  - "[[ai-gateway]]"
  - "[[agent-registry]]"
---

# Agent Fleet Management（Agent 舰队管理）

## 摘要

Fleet management 是把企业里的全部 agent 当作一笔资产来运营：清点有哪些、健康如何、各是什么版本、花了多少钱、出了事能不能一次触达全部。它和 Agent Platform 的区别不在"管一个还是管全部"——Platform 也管它托管的成百上千个 agent；区别在于 Platform 管造和跑、治理止于自己托管的 agent，fleet management 管跨平台的运营，不论 agent 是谁建的、跑在哪。

"fleet"这个词有好几种用法：Kubernetes 里指多集群管理，Entra 语境里窄义指一个 multi-instance blueprint 派生的一批 Agent ID；它也不同于 swarm——fleet 是运营模型，swarm 是协作拓扑。

## Claims

### Claim: Platform 管造和跑、治理止于自己托管的 agent；fleet management 管跨平台的运营——分界是能不能看到别家平台建的 agent、以及是否站在请求路径上
- **ID**：agent-fleet-management-c01
- **来源**：[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 区别不在管一个还是管全部，Agent Platform 也管它托管的成百上千个 agent。三朵云出发点不同：微软从身份和台账出发、出了 Azure 只能只读同步；AWS 从版本和灰度出发、整个 fleet 换模型要自己写脚本；Google 从网络数据面出发、跨云网关还没上线。跨云方案分 SaaS 套件、中立控制面、云厂商外延、开源自建四类。

### Claim: 选 fleet 方案时做一次"换模型演练"——业务 agent 的一次改全部只对经过网关的流量成立，自带登录的 coding agent 要靠统一启动入口注入指令
- **ID**：agent-fleet-management-c02
- **来源**：[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **置信度**：0.5
- **状态**：active

> 演练按"找出受影响的 agent → 改配置 → 灰度 → 观测 → 全量"走一遍，用来对照各家：AWS 在版本与灰度两步最顺手，但只能回答 AgentCore 上的 agent，整个 fleet 换模型要自己写脚本。

### Claim: 自建 agent fleet 时，选身份的代码、token broker 和 blueprint 数量都是安全边界——选身份只信运行时自己的键、token broker 与不可信代码隔离、按 agent 授权由运行时做
- **ID**：agent-fleet-management-c03
- **来源**：[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> Entra 语境里的窄义 fleet 就是 multi-instance blueprint 派生的一批 Agent ID；`access_agent` scope 全 fleet 共用 audience，所以"哪个 agent 能动哪个资源"必须由运行时判断。blueprint 泄露会波及它派生的全部子身份，这也是 blueprint 按信任边界拆的原因（见 [[entra-agent-id]]）。

## 冲突与演进

- 2026-11-29：新建（harvest 11-26 建议 🟡，本次裁决建页）。系列 06 的两条 Claim 由 [[agent-platform]] 移入本页。顾虑：同系列同日成文，外部独立引用只有 Lyzr / Gartner 一组，再有独立来源时复核置信度。

## 关联概念

- [[agent-platform]] — `extends` 把 platform 的治理延伸到跨平台：不论 agent 是谁建的、跑在哪
- [[entra-agent-id]] — `uses` 微软从身份和台账出发做 fleet；窄义 fleet 是 multi-instance blueprint
- [[ai-gateway]] — `uses` 一次改全部只对经过网关的流量成立
- [[agent-registry]] — `uses` 清点依赖注册与同步

## 来源日记

- [[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]] — 两个范围、五个指标、两条分界、三朵云、跨云四类方案、换模型演练
- [[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]] — Entra 窄义 fleet 与自建 fleet 的安全边界
- [[Agent基础设施系列05：完整Agent方案的三条路线]] — 七层方案与微软栈边界
