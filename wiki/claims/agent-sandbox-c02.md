---
title: "Kata 是\"容器的接口、VM 的边界\"——隔离单位是 pod；与 microVM 的真正区别是 VM 由 Kubernetes 管还是由沙箱系统直接管"
id: agent-sandbox-c02
tags:
  - wiki
  - claim
---

### Claim: Kata 是"容器的接口、VM 的边界"——隔离单位是 pod；与 microVM 的真正区别是 VM 由 Kubernetes 管还是由沙箱系统直接管
- **ID**：agent-sandbox-c02
- **关于**：[[agent-sandbox]]、[[kata-containers]]、[[aks-vs-aca-sandbox]]
- **关于关系**：[[aks-vs-aca-sandbox]] `uses` [[kata-containers]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]、[[Agent基础设施系列03：kagent与Agent-Substrate]]、[[Agent基础设施系列11：AKS与ACA的沙箱选型]]
- **首次出现**：2026-11-02
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列03：kagent与Agent-Substrate]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列11：AKS与ACA的沙箱选型]]
  - 官方文档｜2026-12-28｜支持｜[Pod sandboxing with AKS](https://learn.microsoft.com/en-us/azure/aks/use-pod-sandboxing)｜每个沙箱化 Pod 是带独立 guest kernel 的轻量 VM
  - 官方文档｜2026-12-28｜限定｜[Pod sandboxing with AKS（kata-vm-isolation-v2 预览）](https://learn.microsoft.com/en-us/azure/aks/use-pod-sandboxing)｜v2 预览从暂停的预初始化模板 VM 克隆 pod，要求 K8s 1.34+、Azure Linux，预览不在 SLA 内；这是模板克隆，不是会话级快照恢复
  - 官方文档｜2026-12-28｜支持｜[agent-sandbox threat model](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/docs/security/threat_model.md)｜Agent Sandbox 自己不实现隔离，通过 RuntimeClass 配置 gVisor / Kata
  - 官方文档｜2026-12-28｜限定｜[OpenSandbox secure-container guide](https://github.com/alibaba/OpenSandbox/blob/main/docs/guides/secure-container.md)｜毫秒级 Firecracker 暂停恢复走独立的 Fast Sandbox 后端，而不是 kata-fc
- **复核**：2026-12-28 修订——依据：[Pod sandboxing with AKS](https://learn.microsoft.com/en-us/azure/aks/use-pod-sandboxing)、[Pod sandboxing with AKS（kata-vm-isolation-v2 预览）](https://learn.microsoft.com/en-us/azure/aks/use-pod-sandboxing)、[agent-sandbox threat model](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/docs/security/threat_model.md)

> 对 Kubernetes 来说 Kata 实现与 runc 相同的 OCI / CRI 接口，镜像与 kubectl 用法不变；物理上每个 pod 是一个带 guest kernel 的轻量 VM，pod 内多个容器只有容器级隔离——所以 agent 可信、生成代码不可信时，执行器要放进单独的沙箱 pod。Kata 底下可接 QEMU / Cloud Hypervisor / Firecracker，与 Firecracker 不是并列技术。经 Kata 由 Kubernetes 管：一 pod 一 VM，生命周期跟 pod 走；沙箱系统直接管 VMM（OpenSandbox Fast Sandbox（Firecracker）运行时、Agent Substrate microVM worker、E2B）：能做毫秒级快照恢复、整 VM 内存连文件系统快照后跨机恢复，代价是多一套 VM 管理组件、依赖嵌套虚拟化。gVisor 用户态内核拦截系统调用，隔离强度介于容器与 VM 之间。VM 只挡内核逃逸，挡不住 agent 拿合法 token 做不该做的操作。

> 合并自 aks-vs-aca-sandbox-c02（2026-12-21）：放到 Azure 选型上，Kata 交给 Kubernetes、生命周期跟着 Pod 走；ACA 直接管 microVM，快照、挂起恢复、克隆是基本操作。agent 会话长、大部分时间在等，需要的正是挂起恢复与克隆；AKS 要做到同样的事，要么等 Kata v2（kata-vm-isolation-v2，当前预览，从预初始化模板 VM 克隆 pod，还不是会话级快照恢复）成熟，要么换 OpenSandbox 的 Fast Sandbox（Firecracker）这类自己管 VMM 的方案。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8a87fdac
- 2026-12-28 16:18｜/revalidate｜最近更新 2026-12-21→2026-12-28；复核 2026-12-21 合并——并入重复 Claim aks-vs-aca-sa…→2026-12-28 修订——依据：[Pod sandboxing with …；新增证据 官方文档/支持、官方文档/限定、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：核心判断仍成立（AKS 文档、agent-sandbox 文档均确认 Kata 是 pod 级 VM、走 RuntimeClass）；但 AKS 现在有 `kata-vm-isolation-v2` 预览（从暂停的预初始化模板 VM 克隆 pod），且 OpenSandbox 的 Kubernetes 路径也已有暂停恢复，"AKS 要等 Kata v2 快照恢复成熟"需改为更准确的表述。｜校验 8d3c87ad
