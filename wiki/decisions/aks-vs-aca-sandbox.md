---
title: "AKS Pod Sandboxing vs ACA Sandboxes"
created: "2026-11-29"
updated: "2026-11-29"
tags:
  - wiki
  - decision
  - sandbox
  - aks
  - aca-sandboxes
aliases:
  - "AKS 与 ACA 的沙箱选型"
decision_status: "active"
related_concepts:
  - "[[agent-sandbox]]"
  - "[[kata-containers]]"
  - "[[aca-sandboxes]]"
  - "[[harness-terminal-sandbox]]"
related_methods:
  - "[[agent-in-sandbox-remote-control]]"
---

# AKS Pod Sandboxing vs ACA Sandboxes（AKS 与 ACA 的沙箱选型）

## 背景

在 Azure 上让 agent 跑模型生成的代码，有两条主路：AKS 上开 Pod Sandboxing，用 Kata 给每个 Pod 套一台轻量 VM；或者用 Azure Container Apps 的 Sandboxes，直接调 API 要一台 microVM。两者名字都叫沙箱，但一个是隔离原语、一个是完整的托管沙箱服务，直接比是拿一块砖和一栋房子比。

## 选项分析

### 选项 A: AKS + Pod Sandboxing（加沙箱编排与出站管控）

- **优势**：隔离原语 v1 是 GA；可用区和 SLA 跟着集群走；身份可细到每个 Pod（workload identity）；能接 Agent Grid；部署在主权云也可行
- **劣势**：只给了隔离这一层，预热、分配、回收、出站与凭据都要自己拼（agent-sandbox / OpenSandbox、egress 代理、凭据代理），拼完还要运维节点与容量
- **适用条件**：已有 AKS 平台团队、要求运行时自主可控和深度定制、有硬性可用性或合规要求

### 选项 B: ACA Sandboxes

- **优势**：镜像、规格档位、快照、挂起恢复、fan-out、沙箱外出站代理与凭据注入都现成；不管节点；秒级启动
- **劣势**：没有可用性 SLA、不支持可用区、单区域；出站默认放开；托管身份按组共享、数据面只有一个 Owner 角色；接不进 Agent Grid
- **适用条件**：需要挂起恢复、带状态的工作区和快速 fan-out，希望出站与凭据有现成方案，能接受当前的可靠性边界

### 选项 C: ACA dynamic sessions

- **优势**：池子托管分配和回收，接入最轻
- **劣势**：请求级、用完即弃，不保留状态
- **适用条件**：只执行一段代码、不需要状态

## 决策结论

- **选择**：按五个问题依次分流——只跑一段代码、用完即弃 → dynamic sessions；有可用区、合同 SLA 或主权云要求 → AKS；出站要接 Agent Grid 或身份网络要细到每个沙箱 → AKS（不想管节点可评估 Agent Sandbox 集群扩展的 ACI 运行时）；团队已运维 AKS 且要自主可控 → AKS + Kata + 沙箱编排；要挂起恢复、有状态工作区、快速 fan-out → ACA Sandboxes（上线前补齐出站默认拒绝、按信任等级拆组、key 走代理注入、数据放外部四件事）；需求不清 → 先用 ACA 做原型
- **理由**：两边是同一个 VMM（Cloud Hypervisor），隔离强度同级，差别在 VM 之上——ACA 产品化程度最高，AKS 可控程度最高
- **放弃理由**：不按"哪个更安全"选，因为墙的厚度相同；也不按"ACA 更像生产级产品"一句话选，因为产品完整度与可靠性、治理是两件事
- **前提假设**：ACA 无 SLA、无可用区、组级身份共享、不支持 Agent Grid 这几条仍成立；任何一条改变（如 ACA 加了 SLA 或接入 Agent Grid），第 2、3 问的分流要重新评估

## 影响范围

- **受影响的概念**：[[agent-sandbox]]、[[kata-containers]]、[[aca-sandboxes]]
- **受影响的方法**：[[agent-in-sandbox-remote-control]]

## 验证状态

- **验证方式**：两边各自实测创建、出站、挂起恢复与 agent 驱动；可靠性条款以官方文档为准
- **当前状态**：部分验证
- **验证证据**：ACA 一侧完整实测过（系列 12~14），VMM 由快照元数据确认；AKS 一侧沿用系列 01 补充与 AKS Agent Runtime 系列的实测；组合方案（长会话放 ACA、强治理批处理放 AKS）未实践

## Claims

### Claim: ACA 是 Azure 上产品化程度最高的 agent 沙箱、AKS 是可控程度最高的——把"产品完整度"和"可靠性与治理"分开看，前者 ACA 领先，后者 ACA 还不能直接上生产
- **ID**：aks-vs-aca-sandbox-c01
- **来源**：[[Agent基础设施系列11：AKS与ACA的沙箱选型]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 能力分层对照：隔离两边都现成；环境模板、分配预热、状态快照、回收、出站与凭据 ACA 现成、AKS 自建；身份粒度 AKS 可细到每个 Pod、ACA 组内共享；可靠性 AKS 跟着集群走、ACA 无 SLA 无可用区单区域。

### Claim: Kata 和 microVM 不是两种隔离技术，差别在谁管这台 VM——Kata 交给 Kubernetes，生命周期跟着 Pod 走；ACA 直接管 microVM，快照、挂起恢复、克隆是基本操作
- **ID**：aks-vs-aca-sandbox-c02
- **来源**：[[Agent基础设施系列11：AKS与ACA的沙箱选型]]、[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> agent 会话长、大部分时间在等，需要的正是挂起恢复与克隆；AKS 要做到同样的事，要么等 Kata v2 快照恢复成熟，要么换 OpenSandbox 的 Firecracker 运行时这类自己管 VMM 的方案。

## 关联概念

- [[agent-sandbox]] — `part-of` 执行平面隔离层的选型
- [[kata-containers]] — `uses` 选项 A 的隔离原语
- [[aca-sandboxes]] — `uses` 选项 B

## 关联方法

- [[agent-in-sandbox-remote-control]] — `uses` 选 ACA 后 agent 整个装进去的用法

## 来源

- [[Agent基础设施系列11：AKS与ACA的沙箱选型]] — Kata 与 microVM、能力分层、决策树、上线前要补的事
- [[Agent基础设施系列09：AKS-Pod-Sandboxing]] — AKS 一侧的能力与限制
- [[Agent基础设施系列10：ACA-Sandboxes]] — ACA 一侧的能力与可靠性
