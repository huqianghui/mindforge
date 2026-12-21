---
title: "Kata 和 microVM 不是两种隔离技术，差别在谁管这台 VM——Kata 交给 Kubernetes，生命周期跟着 Pod 走；ACA 直接管 microVM，快照、挂起恢复、克隆是基本操作"
id: aks-vs-aca-sandbox-c02
tags:
  - wiki
  - claim
---

### Claim: Kata 和 microVM 不是两种隔离技术，差别在谁管这台 VM——Kata 交给 Kubernetes，生命周期跟着 Pod 走；ACA 直接管 microVM，快照、挂起恢复、克隆是基本操作
- **ID**：aks-vs-aca-sandbox-c02
- **关于**：[[aks-vs-aca-sandbox]]、[[kata-containers]]
- **关于关系**：[[aks-vs-aca-sandbox]] `uses` [[kata-containers]]
- **来源**：[[Agent基础设施系列11：AKS与ACA的沙箱选型]]、[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active
- **支持**：[[agent-sandbox-c02]] — 近重复：Kata 与 microVM 的差别在谁来管 VM，而不是隔离技术不同

> agent 会话长、大部分时间在等，需要的正是挂起恢复与克隆；AKS 要做到同样的事，要么等 Kata v2 快照恢复成熟，要么换 OpenSandbox 的 Firecracker 运行时这类自己管 VMM 的方案。
