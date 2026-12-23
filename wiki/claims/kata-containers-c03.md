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
- **最近核实**：2026-11-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列09：AKS-Pod-Sandboxing]]
  - 官方文档｜2026-11-27｜支持｜[Overview of Pod sandboxing in AKS](https://learn.microsoft.com/en-us/azure/aks/concepts-pod-sandboxing)

> 固定规格是因为调整 VM 大小需要内存热插拔，与模板用的写时复制快照恢复路径不兼容。几处坑：feature flag `KataVMIsolationV2Preview` 必须先于建池注册，事后 `az aks update` 或升级节点镜像都拿不到；模板初始化用 DaemonSet 以 root 在节点上跑 `kata-ctl factory init`；emptyDir 要显式写成内存盘；迁移就是重建 Pod；v2 不支持 NAP。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cff4db6e
