---
title: "Pod VM 只提供计算隔离——控制面、存储与数据路径、cluster-admin 都在墙外；hostPath 会削弱隔离，特权 Pod 只拿到 guest root，Defender for Containers 不评估 Kata Pod"
id: kata-containers-c02
tags:
  - wiki
  - claim
---

### Claim: Pod VM 只提供计算隔离——控制面、存储与数据路径、cluster-admin 都在墙外；hostPath 会削弱隔离，特权 Pod 只拿到 guest root，Defender for Containers 不评估 Kata Pod
- **ID**：kata-containers-c02
- **关于**：[[kata-containers]]
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **最近核实**：2026-11-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列09：AKS-Pod-Sandboxing]]
  - 官方文档｜2026-11-27｜支持｜[Pod sandboxing considerations on AKS](https://learn.microsoft.com/en-us/azure/aks/considerations-pod-sandboxing)

> 官方文档以 Important 写明单靠 Pod Sandboxing 做不到 hard multitenancy。hostPath 把宿主文件系统直接暴露进容器（`/dev` 例外，挂的是 guest 的），建议用内置策略 "Kubernetes cluster pods should only use allowed volume types" 设 Deny 去掉 hostPath；也不支持 host network。网络、身份、治理要另配。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d6a9fbb2
