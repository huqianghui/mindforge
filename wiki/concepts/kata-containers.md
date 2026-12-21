---
title: "Kata Containers"
created: "2026-11-29"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - sandbox
  - kata-containers
  - kubernetes
  - aks
aliases:
  - "Kata 容器"
  - "Kata"
  - "AKS Pod Sandboxing"
  - "Pod Sandboxing"
related:
  - "[[agent-sandbox]]"
  - "[[aca-sandboxes]]"
  - "[[aks-vs-aca-sandbox]]"
  - "[[harness-terminal-sandbox]]"
---

# Kata Containers（Kata 容器）

## 摘要

Kata Containers 是"容器的接口、VM 的边界"：对 Kubernetes 来说它是一个实现 OCI / CRI 的容器运行时，pod、镜像、`kubectl exec` 的用法都不变；物理上每个 pod 跑在一台带独立 guest kernel 的轻量 VM 里，VM 里由 kata-agent 再按普通容器的方式起 pod 的各个容器。底下可以接 QEMU、Cloud Hypervisor、Firecracker 等不同的 VMM。

AKS 把它做成了内置的 **Pod Sandboxing**：节点池加 `--workload-runtime KataVmIsolation` 获得能力，Pod 写 `runtimeClassName` 才真正进 VM。它是 agent 沙箱执行平面里的隔离原语，只回答"这段代码在哪种墙后面跑"，预热、分配、回收、出站与凭据都在它上面那几层。

## Claims

### Claim: AKS Pod Sandboxing 是两层开关——节点池的 workload-runtime 只让节点具备能力，Pod 写了 runtimeClassName 才进 VM；漏写不报错，照样以 runc 跑起来
- **ID**：kata-containers-c01
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]、[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 节点池要同时满足 Azure Linux、支持嵌套虚拟化的第二代 VM 规格，已有普通池不能"打开"，只能新加池；NAP（Karpenter）走 `AKSNodeClass` 的 `spec.workloadRuntime`，要求 Kubernetes 1.32 以上与 Azure Linux 3。同一个 Kata 节点上沙箱 Pod 与普通 Pod 可以混跑，模板里漏写一行 runtimeClassName，Pod 就是一个跑在沙箱节点上、没有任何 VM 隔离的普通 Pod。

### Claim: Pod VM 只提供计算隔离——控制面、存储与数据路径、cluster-admin 都在墙外；hostPath 会削弱隔离，特权 Pod 只拿到 guest root，Defender for Containers 不评估 Kata Pod
- **ID**：kata-containers-c02
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 官方文档以 Important 写明单靠 Pod Sandboxing 做不到 hard multitenancy。hostPath 把宿主文件系统直接暴露进容器（`/dev` 例外，挂的是 guest 的），建议用内置策略 "Kubernetes cluster pods should only use allowed volume types" 设 Deny 去掉 hostPath；也不支持 host network。网络、身份、治理要另配。

### Claim: v2 运行时（预览）把宿主开销从 600Mi 降到 32Mi、换 Rust 实现、可从暂停的模板 VM 克隆新沙箱；但模板模式下每台 VM 固定 2GiB、2 vCPU，不管 limit 写多少
- **ID**：kata-containers-c03
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 固定规格是因为调整 VM 大小需要内存热插拔，与模板用的写时复制快照恢复路径不兼容。几处坑：feature flag `KataVMIsolationV2Preview` 必须先于建池注册，事后 `az aks update` 或升级节点镜像都拿不到；模板初始化用 DaemonSet 以 root 在节点上跑 `kata-ctl factory init`；emptyDir 要显式写成内存盘；迁移就是重建 Pod；v2 不支持 NAP。

### Claim: Kata 的资源账按 VM 规格先占住——内存 limit 定死 VM 大小，小数 CPU 向上取整，不写 limit 时 v1 给 512Mi VM 且 cgroup 无上限
- **ID**：kata-containers-c04
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]、[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> limit 写 2.5 核，VM 分到 3 个 vCPU、cgroup 仍按 2.5 限；节点预留 = RuntimeClass CPU overhead + requests.cpu。文档自身有一处不一致：RuntimeClass 表说 v1 是"600Mi 固定"，参考用量表里 overhead 却从 16Mi 涨到 1Gi；实测是 600Mi 固定，2Gi 的 Pod 在节点上扣 2648Mi，以 `kubectl get runtimeclass` 看到的为准。

### Claim: AKS 上的 Kata 用 Cloud Hypervisor 作 VMM——和 ACA Sandboxes 快照元数据里的 vmmType 是同一个，两边的墙同一量级
- **ID**：kata-containers-c05
- **来源**：[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]、[[Agent基础设施系列11：AKS与ACA的沙箱选型]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> AKS 侧 `configuration.toml` 里 hypervisor 是 `/usr/bin/cloud-hypervisor`，宿主跑在 Microsoft Hypervisor 的 root partition 上；ACA 文档没写 VMM，但建快照时 API 返回 `"vmmType": "cloudhypervisor"`。所以选型不该在隔离强度上分高下，差别在 VM 之上能做什么（见 [[aks-vs-aca-sandbox]]）。正式安全评审时 ACA 一侧仍以微软书面说明为准。

## 冲突与演进

- 2026-11-29：v1 的 RuntimeClass overhead，官方文档 9 月版写"约 88Mi、cgroup 上限 600Mi"，11 月版改成"600Mi 固定"，参考用量表又是随 VM 大小增长的值；实测与 11 月版一致。

## 关联概念

- [[agent-sandbox]] — `part-of` 执行平面里的隔离原语
- [[aca-sandboxes]] — `contrasts` 同一个 VMM，一个是 Kubernetes 管 VM，一个是沙箱系统直接管 microVM
- [[harness-terminal-sandbox]] — `contrasts` VM 级边界 vs 本机上的策略级限制

## 来源日记

- [[Agent基础设施系列09：AKS-Pod-Sandboxing]] — 两层开关、计算隔离边界、v1 与 v2、资源规则、限制与前提
- [[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]] — 换的是哪一层、Kata 节点镜像、混跑单向、资源账实测
- [[Agent基础设施系列02：Kubernetes上的Agent沙箱]] — Kata 是 VM 还是容器、与 microVM 的关系
- [[Agent基础设施系列11：AKS与ACA的沙箱选型]] — 与 ACA microVM 的逐项对比
