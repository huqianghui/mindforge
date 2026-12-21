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
- **置信度**：0.8
- **状态**：active

> 官方文档以 Important 写明单靠 Pod Sandboxing 做不到 hard multitenancy。hostPath 把宿主文件系统直接暴露进容器（`/dev` 例外，挂的是 guest 的），建议用内置策略 "Kubernetes cluster pods should only use allowed volume types" 设 Deny 去掉 hostPath；也不支持 host network。网络、身份、治理要另配。
