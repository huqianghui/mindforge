---
title: "Kata 换的只是 containerd 下面的 shim，但 AKS 的 Kata 节点池是另一种节点镜像——不能在普通池上开启；RuntimeClass 名与 handler 名不同；混跑只能单向"
id: agent-sandbox-c12
tags:
  - wiki
  - claim
---

### Claim: Kata 换的只是 containerd 下面的 shim，但 AKS 的 Kata 节点池是另一种节点镜像——不能在普通池上开启；RuntimeClass 名与 handler 名不同；混跑只能单向
- **ID**：agent-sandbox-c12
- **关于**：[[agent-sandbox]]、[[kata-containers]]
- **来源**：[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-29
- **最近核实**：2026-11-15
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]｜步骤：AKS Kata 节点池上查看 shim 与节点配置

> kubelet 与 containerd 都不换：kubelet 从 `runtimeClassName` 取 handler 交给 containerd，handler 为 `kata` 时拉起 `containerd-shim-kata-v2`，由它起 cloud-hypervisor、virtiofsd，再经 vsock 让 VM 里的 kata-agent 建容器；每个 Kata Pod 在宿主多出 shim（约 53 MB）、VMM（约 140~170 MB）、两个 virtiofsd 四个进程，宿主 `ps` 看不到容器进程。但 Kata 节点是单独的节点镜像（带 mshv 内核、有 `/dev/mshv` 无 `/dev/kvm`，节点本身作为 Microsoft Hypervisor 的 root partition 运行），普通节点有 `/dev/kvm` 却没有任何 Kata 组件——所以只能新建 `--workload-runtime KataVmIsolation` 的池，Azure Linux、Gen2、非 Arm64、不能同开 FIPS / Trusted Launch 都落在镜像这一层。`kata-vm-isolation` 这个 RuntimeClass 建集群时就有，查得到不代表有节点能跑；它的 handler 是 `kata`，自己写 RuntimeClass 要填 handler 名。混跑：RuntimeClass 的 scheduling 段在准入时合进 nodeSelector，Kata Pod 只会上 Kata 节点——`nodeName` 硬塞普通节点被 kubelet 以 NodeAffinity 拒绝，去掉 scheduling 段再塞则卡在 ContainerCreating（`no runtime for "kata" is configured`）；反过来普通 Pod 能落到没打污点的 Kata 节点上，以 runc 运行、和所有 Pod VM 的 VMM 共用宿主内核。节点上另有 Rust 版 shim（handler `kata-v2`）与机密容器 `kata-cc`，没有对应 RuntimeClass，未验证。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e936c6d9
