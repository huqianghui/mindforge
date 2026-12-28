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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[aks-vs-aca-sandbox-c01]] ACA 是 Azure 上产品化程度最高的 agent 沙箱、AKS 是可控程度最高的——把"产品完整度"和"可靠性与治理"分开看，前者 ACA 领先，后者 ACA 还不能直接上生产（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-sandbox-c02]] Kata 是"容器的接口、VM 的边界"——隔离单位是 pod；与 microVM 的真正区别是 VM 由 Kubernetes 管还是由沙箱系统直接管（可用 · active）

**说明本页关联的 Claim**

- 本页 `belongs-to` [[agent-sandbox]]：[[aks-vs-aca-sandbox-c01]]
- 本页 `uses` [[kata-containers]]：[[agent-sandbox-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c01）
- 2026-12-21：重复 Claim aks-vs-aca-sandbox-c02 并入 [[agent-sandbox-c02]] 后删除

## 关联概念

- [[agent-sandbox]] — `belongs-to` 执行平面隔离层的选型
- [[kata-containers]] — `uses` 选项 A 的隔离原语
- [[aca-sandboxes]] — `uses` 选项 B

## 关联方法

- [[agent-in-sandbox-remote-control]] — `uses` 选 ACA 后 agent 整个装进去的用法

## 来源

- [[Agent基础设施系列11：AKS与ACA的沙箱选型]] — Kata 与 microVM、能力分层、决策树、上线前要补的事
- [[Agent基础设施系列09：AKS-Pod-Sandboxing]] — AKS 一侧的能力与限制
- [[Agent基础设施系列10：ACA-Sandboxes]] — ACA 一侧的能力与可靠性

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 aks-vs-aca-sandbox `part-of` agent-sandbox｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 ba8a3954
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜新增关系 aks-vs-aca-sandbox `belongs-to` agent-sandbox；去掉关系 aks-vs-aca-sandbox `part-of` agent-sandbox｜—｜决策归属改用 belongs-to：决策不是概念的组成部分，单独成一种不传递的关系（用户裁决 2026-12-23）｜校验 9c17d91a
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[aks-vs-aca-sandbox]] `uses` [[aca-sandboxes]]｜—｜批准关系 [[aks-vs-aca-sandbox]] `uses` [[aca-sandboxes]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9c17d91a
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[aks-vs-aca-sandbox]] `uses` [[agent-in-sandbox-remote-control]]｜—｜批准关系 [[aks-vs-aca-sandbox]] `uses` [[agent-in-sandbox-remote-control]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9c17d91a
