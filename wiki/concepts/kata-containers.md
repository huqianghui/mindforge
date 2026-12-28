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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[kata-containers-c01]] AKS Pod Sandboxing 是两层开关——节点池的 workload-runtime 只让节点具备能力，Pod 写了 runtimeClassName 才进 VM；漏写不报错，照样以 runc 跑起来（可用 · active）
- [[kata-containers-c02]] Pod VM 只提供计算隔离——控制面、存储与数据路径、cluster-admin 都在墙外；hostPath 会削弱隔离，特权 Pod 只拿到 guest root，Defender for Containers 不评估 Kata Pod（可用 · active）
- [[kata-containers-c03]] v2 运行时（预览）把宿主开销从 600Mi 降到 32Mi、换 Rust 实现、可从暂停的模板 VM 克隆新沙箱；但模板模式下每台 VM 固定 2GiB、2 vCPU，不管 limit 写多少（可用 · active）
- [[kata-containers-c04]] Kata 改变了容量与调试的算法——资源账按 VM 规格先占住：内存 limit 定死 VM 大小（不写 limit 时 v1 给 512Mi VM 且 cgroup 无上限），小数 CPU 向上取整；kubelet 的 port-forward 不通（可用 · active）
- [[kata-containers-c05]] AKS 上的 Kata 用 Cloud Hypervisor 作 VMM——和 ACA Sandboxes 快照元数据里的 vmmType 是同一个，两边的墙同一量级（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-sandbox-c01]] 沙箱拆成三件事——隔离原语、环境的分配与回收、出站与凭据；Kata 与 agent-sandbox / OpenSandbox 是上下两层，只靠 runtimeClassName 衔接（待验证 · active）
- [[agent-sandbox-c02]] Kata 是"容器的接口、VM 的边界"——隔离单位是 pod；与 microVM 的真正区别是 VM 由 Kubernetes 管还是由沙箱系统直接管（可用 · active）
- [[agent-sandbox-c09]] 多租户平台上 harness 自身也当不可信——编码 harness 连同工具与工作区整个放进 Kata、沙箱内免确认运行；判断标准不按命令分，而按"内容是否由模型 / 不可信数据决定 + 能碰到什么"（待验证 · active）
- [[agent-sandbox-c12]] Kata 换的只是 containerd 下面的 shim，但 AKS 的 Kata 节点池是另一种节点镜像——不能在普通池上开启；RuntimeClass 名与 handler 名不同；混跑只能单向（已验证 · active）
- [[agent-sandbox-c13]] 沙箱底线要逐条验证并配对照组——不加出站策略的 Pod 能从 IMDS 取到节点 kubelet 身份的 Azure token；AKS 不会自动给 Kata 池打污点（已验证 · active）
- [[agent-sandbox-c20]] 池化沙箱不套用服务端的隔离运行时配置——Pool 模板漏写 runtimeClassName 就静默跑成 runc，且宽松 toleration 会让它混跑在 Kata 节点上（已验证 · active）
- [[agent-sandbox-c22]] 暂停语义两种——agent-sandbox 的 Suspended 只留 PVC、OpenSandbox 的快照保留整个 rootfs；预热池补货与暂停恢复抢同一份 Kata 容量（已验证 · active）

**说明本页关联的 Claim**

- [[aca-sandboxes]] `contrasts` 本页：[[kata-containers-c05]]
- [[aks-vs-aca-sandbox]] `uses` 本页：[[agent-sandbox-c02]]
- 本页 `part-of` [[agent-sandbox]]：[[agent-sandbox-c01]]、[[agent-sandbox-c20]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-29：v1 的 RuntimeClass overhead，官方文档 9 月版写"约 88Mi、cgroup 上限 600Mi"，11 月版改成"600Mi 固定"，参考用量表又是随 VM 大小增长的值；实测与 11 月版一致。
- 2026-12-21：重复 Claim agent-sandbox-c03 并入 [[kata-containers-c04]] 后删除

## 关联概念

- [[agent-sandbox]] — `part-of` 执行平面里的隔离原语
- [[harness-terminal-sandbox]] — `contrasts` VM 级边界 vs 本机上的策略级限制

## 来源日记

- [[Agent基础设施系列09：AKS-Pod-Sandboxing]] — 两层开关、计算隔离边界、v1 与 v2、资源规则、限制与前提
- [[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]] — 换的是哪一层、Kata 节点镜像、混跑单向、资源账实测
- [[Agent基础设施系列02：Kubernetes上的Agent沙箱]] — Kata 是 VM 还是容器、与 microVM 的关系
- [[Agent基础设施系列11：AKS与ACA的沙箱选型]] — 与 ACA microVM 的逐项对比

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 kata-containers `part-of` agent-sandbox｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 48815eef
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[kata-containers]] `contrasts` [[harness-terminal-sandbox]]｜—｜批准关系 [[kata-containers]] `contrasts` [[harness-terminal-sandbox]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 48815eef
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 kata-containers `contrasts` aca-sandboxes｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 2ada62b9
