---
title: "AKS Pod Sandboxing 是两层开关——节点池的 workload-runtime 只让节点具备能力，Pod 写了 runtimeClassName 才进 VM；漏写不报错，照样以 runc 跑起来"
id: kata-containers-c01
tags:
  - wiki
  - claim
---

### Claim: AKS Pod Sandboxing 是两层开关——节点池的 workload-runtime 只让节点具备能力，Pod 写了 runtimeClassName 才进 VM；漏写不报错，照样以 runc 跑起来
- **ID**：kata-containers-c01
- **关于**：[[kata-containers]]
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]、[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 节点池要同时满足 Azure Linux、支持嵌套虚拟化的第二代 VM 规格，已有普通池不能"打开"，只能新加池；NAP（Karpenter）走 `AKSNodeClass` 的 `spec.workloadRuntime`，要求 Kubernetes 1.32 以上与 Azure Linux 3。同一个 Kata 节点上沙箱 Pod 与普通 Pod 可以混跑，模板里漏写一行 runtimeClassName，Pod 就是一个跑在沙箱节点上、没有任何 VM 隔离的普通 Pod。
