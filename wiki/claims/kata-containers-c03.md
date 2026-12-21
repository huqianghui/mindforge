---
title: "v2 运行时（预览）把宿主开销从 600Mi 降到 32Mi、换 Rust 实现、可从暂停的模板 VM 克隆新沙箱；但模板模式下每台 VM 固定 2GiB、2 vCPU，不管 limit 写多少"
id: kata-containers-c03
tags:
  - wiki
  - claim
---

### Claim: v2 运行时（预览）把宿主开销从 600Mi 降到 32Mi、换 Rust 实现、可从暂停的模板 VM 克隆新沙箱；但模板模式下每台 VM 固定 2GiB、2 vCPU，不管 limit 写多少
- **ID**：kata-containers-c03
- **关于**：[[kata-containers]]
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 固定规格是因为调整 VM 大小需要内存热插拔，与模板用的写时复制快照恢复路径不兼容。几处坑：feature flag `KataVMIsolationV2Preview` 必须先于建池注册，事后 `az aks update` 或升级节点镜像都拿不到；模板初始化用 DaemonSet 以 root 在节点上跑 `kata-ctl factory init`；emptyDir 要显式写成内存盘；迁移就是重建 Pod；v2 不支持 NAP。
