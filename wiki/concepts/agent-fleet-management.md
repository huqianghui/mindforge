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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-fleet-management-c01]] Platform 管造和跑、治理止于自己托管的 agent；fleet management 管跨平台的运营——分界是能不能看到别家平台建的 agent、以及是否站在请求路径上（待验证 · active）
- [[agent-fleet-management-c02]] 选 fleet 方案时做一次"换模型演练"——业务 agent 的一次改全部只对经过网关的流量成立，自带登录的 coding agent 要靠统一启动入口注入指令（待验证 · active）
- [[agent-fleet-management-c03]] 自建 agent fleet 时，选身份的代码、token broker 和 blueprint 数量都是安全边界——选身份只信运行时自己的键、token broker 与不可信代码隔离、按 agent 授权由运行时做（待验证 · active）
<!-- CLAIMS:END -->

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

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-fleet-management `extends` agent-platform｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 6c0eb03c
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-fleet-management]] `uses` [[agent-registry]]｜—｜批准关系 [[agent-fleet-management]] `uses` [[agent-registry]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6c0eb03c
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-fleet-management]] `uses` [[ai-gateway]]｜—｜批准关系 [[agent-fleet-management]] `uses` [[ai-gateway]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6c0eb03c
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-fleet-management]] `uses` [[entra-agent-id]]｜—｜批准关系 [[agent-fleet-management]] `uses` [[entra-agent-id]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6c0eb03c
