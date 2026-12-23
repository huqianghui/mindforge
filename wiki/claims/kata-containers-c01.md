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
- **最近核实**：2026-11-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列09：AKS-Pod-Sandboxing]]
  - 推断｜2026-11-27｜支持｜[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
  - 官方文档｜2026-11-27｜支持｜[Pod sandboxing with AKS](https://learn.microsoft.com/en-us/azure/aks/use-pod-sandboxing)
  - 官方文档｜2026-11-27｜支持｜[Overview of Pod sandboxing in AKS](https://learn.microsoft.com/en-us/azure/aks/concepts-pod-sandboxing)

> 节点池要同时满足 Azure Linux、支持嵌套虚拟化的第二代 VM 规格，已有普通池不能"打开"，只能新加池；NAP（Karpenter）走 `AKSNodeClass` 的 `spec.workloadRuntime`，要求 Kubernetes 1.32 以上与 Azure Linux 3。同一个 Kata 节点上沙箱 Pod 与普通 Pod 可以混跑，模板里漏写一行 runtimeClassName，Pod 就是一个跑在沙箱节点上、没有任何 VM 隔离的普通 Pod。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 dfb61e72
