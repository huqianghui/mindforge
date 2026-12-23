---
title: "同叫\"暂停\"，三种后端留下的东西不同——Substrate 留内存与文件、OpenSandbox + BatchSandbox 留整个 rootfs、agent-sandbox 只留 PVC；有状态连接在哪一种之后都要重建，重连归控制面"
id: agent-runtime-c07
tags:
  - wiki
  - claim
---

### Claim: 同叫"暂停"，三种后端留下的东西不同——Substrate 留内存与文件、OpenSandbox + BatchSandbox 留整个 rootfs、agent-sandbox 只留 PVC；有状态连接在哪一种之后都要重建，重连归控制面
- **ID**：agent-runtime-c07
- **关于**：[[agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列05：会话生命周期与回收]]、[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]、[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-29
- **最近核实**：2026-11-16
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列05：会话生命周期与回收]]｜步骤：三种沙箱后端分别暂停再恢复，对比留下的内存、文件与进程
  - 官方文档｜2026-11-16｜支持｜[About Agent Substrate on GKE](https://docs.cloud.google.com/kubernetes-engine/ai-ml/about-agent-substrate)
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]

> 三种暂停：Agent Substrate 快照内存与本地文件，恢复低于一秒、进程从冻结处继续，但 GKE 文档写明挂起时不保留打开的网络连接（数据库会话、MCP 连接都要恢复后重连）；OpenSandbox 以 BatchSandbox 作 workload provider 时把 rootfs 提交成镜像，恢复后 `/workspace`、`/tmp`、harness 原生会话文件都在、进程没了（05 实测）；agent-sandbox 的 Suspended 删 Pod 留 PVC，`/tmp` 与 rootfs 都没了（03 补充实测），OpenSandbox 叠在 agent-sandbox 上的生产配置也是这一种。选后端时先问"恢复后要剩什么"：只要文件续接，PVC 就够，但原生会话文件和工作区必须放进 PVC；要进程状态才需要内存快照。共同点是网络连接都不跨暂停——harness 连着的 MCP server、出站网关的长连接、控制面打开的更新流都要在恢复后重建，这一步应由控制面在恢复时显式完成，而不是指望 harness 自己重试。Substrate 部分来自官方文档、未在 AKS 上实测。外部来源：[About Agent Substrate on GKE](https://docs.cloud.google.com/kubernetes-engine/ai-ml/about-agent-substrate)。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b1f9325c
