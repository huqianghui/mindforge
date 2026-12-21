---
title: "Kata 改变了容量与调试的算法——内存按 limit 固定（默认 512Mi）、CPU 向上取整、port-forward 不通"
id: agent-sandbox-c03
tags:
  - wiki
  - claim
---

### Claim: Kata 改变了容量与调试的算法——内存按 limit 固定（默认 512Mi）、CPU 向上取整、port-forward 不通
- **ID**：agent-sandbox-c03
- **关于**：[[agent-sandbox]]、[[kata-containers]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]、[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验

> VM 内存取自 pod 的 memory limit，不设就是 512Mi，跑 Chromium / pandas 易 OOM；写大了就一直被 VM 占着，不像 runc 按实际用量挤占。CPU limit 决定 vCPU 数，`500m` 实际占 1 个 vCPU，估节点能放多少沙箱要按 VM 粒度算。kubelet 的 port-forward 进宿主网络命名空间拨 127.0.0.1，服务在 guest VM 里，连接被拒——调试改 `kubectl exec`，正式访问走 router 或 Service。另：不支持 host network，Defender for Containers 不评估 Kata pod。验证隔离生效：沙箱里 `uname -r` 与节点 kernelVersion 不同。官方文档支撑。AKS 上逐层对账（01 补充实测）：调度扣的是 limit + RuntimeClass overhead——2Gi limit 的 Pod 在节点上记 2648Mi（2048 + 600），不写 resources 的 Pod 只记 600Mi 却照样起一台 512Mi 的 VM；宿主 cgroup `memory.max` 正好是 limit + overhead，`cpu.max` 仍按 500m 限半核，所以 VM 里 1 个 vCPU 只能用一半；**不写 resources 时宿主 cgroup 没有上限**，VMM 与 virtiofsd 的宿主侧开销不受约束。文档写的约 88Mi 宿主开销与实测 RuntimeClass 的 600Mi overhead 对不上，估容量以 `kubectl get runtimeclass` 为准：一台 D8s_v5（32 GiB）按每沙箱 2Gi 约放十个。小镜像已缓存时 Kata 与 runc 从创建到 Ready 都在 2~4 秒，冷启动差距来自大镜像与 harness 启动。
