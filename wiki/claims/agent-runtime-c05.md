---
title: "Kubernetes 原生机制守底线、L7 组件做判断——RBAC 只在 API server 上看主体与动词、NetworkPolicy 只认 IP 与端口；会话、终端用户、资源动作、模型和不可信的决策要另外补，社区组件提供底座、agent 语义这一层要自己写"
id: agent-runtime-c05
tags:
  - wiki
  - claim
---

### Claim: Kubernetes 原生机制守底线、L7 组件做判断——RBAC 只在 API server 上看主体与动词、NetworkPolicy 只认 IP 与端口；会话、终端用户、资源动作、模型和不可信的决策要另外补，社区组件提供底座、agent 语义这一层要自己写
- **ID**：agent-runtime-c05
- **关于**：[[agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]

> 底线：NetworkPolicy 让出站只剩一条路（到网关）、RBAC 让沙箱 SA 无权限而控制面只拿必要权限、RuntimeClass 强制 Kata、ResourceQuota 限容量。判断：网关、授权决策点、控制面。router 鉴权的例子：Kubernetes 鉴权管不到 router 的数据路径（不经 API server）；pods/proxy 让 API server 变数据通道且只能按 Pod 名授权；TokenReview 只认证不授权；每沙箱一组 RoleBinding 变动太频繁——实际做法是只让控制面能进沙箱，用户鉴权放会话 API。按层看：隔离与沙箱编排开源和 AKS 覆盖较好；会话控制面（Dapr / Temporal / Service Bus / PostgreSQL 只是底座）与授权模型（OpenFGA / SPIFFE / Entra 只是底座）是最重的自研。复用时 sidecar 与不可信代码同在一个 VM，判断与凭据要放 Pod 外；Dapr 宜放控制面不进沙箱；这些组件的身份粒度是工作负载不是会话，Pod → 会话映射要自己写。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ab8993d0
