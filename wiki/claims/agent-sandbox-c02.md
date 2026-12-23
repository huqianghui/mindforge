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
- **最近更新**：2026-12-21
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列03：kagent与Agent-Substrate]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列11：AKS与ACA的沙箱选型]]
- **复核**：2026-12-21 合并——并入重复 Claim aks-vs-aca-sandbox-c02（已删除），保留本条

> 对 Kubernetes 来说 Kata 实现与 runc 相同的 OCI / CRI 接口，镜像与 kubectl 用法不变；物理上每个 pod 是一个带 guest kernel 的轻量 VM，pod 内多个容器只有容器级隔离——所以 agent 可信、生成代码不可信时，执行器要放进单独的沙箱 pod。Kata 底下可接 QEMU / Cloud Hypervisor / Firecracker，与 Firecracker 不是并列技术。经 Kata 由 Kubernetes 管：一 pod 一 VM，生命周期跟 pod 走；沙箱系统直接管 VMM（OpenSandbox Firecracker 运行时、Agent Substrate microVM worker、E2B）：能做毫秒级快照恢复、整 VM 内存连文件系统快照后跨机恢复，代价是多一套 VM 管理组件、依赖嵌套虚拟化。gVisor 用户态内核拦截系统调用，隔离强度介于容器与 VM 之间。VM 只挡内核逃逸，挡不住 agent 拿合法 token 做不该做的操作。

> 合并自 aks-vs-aca-sandbox-c02（2026-12-21）：放到 Azure 选型上，Kata 交给 Kubernetes、生命周期跟着 Pod 走；ACA 直接管 microVM，快照、挂起恢复、克隆是基本操作。agent 会话长、大部分时间在等，需要的正是挂起恢复与克隆；AKS 要做到同样的事，要么等 Kata v2 快照恢复成熟，要么换 OpenSandbox 的 Firecracker 运行时这类自己管 VMM 的方案。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8a87fdac
