---
title: "会话这一层没有任何现成组件提供——Kubernetes、AKS、社区项目都只到沙箱为止；双向对账、多副本单写者、快照仓库保留清理、整轮重发时的副作用语义目前没人提供"
id: agent-session-control-plane-c15
tags:
  - wiki
  - claim
---

### Claim: 会话这一层没有任何现成组件提供——Kubernetes、AKS、社区项目都只到沙箱为止；双向对账、多副本单写者、快照仓库保留清理、整轮重发时的副作用语义目前没人提供
- **ID**：agent-session-control-plane-c15
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列05：会话生命周期与回收]]、[[AKS-Agent-Runtime系列06：会话管理与高可用]]、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-15
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列06：会话管理与高可用]]
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
  - 官方文档｜2026-12-28｜支持｜[kubernetes-sigs/agent-sandbox README](https://github.com/kubernetes-sigs/agent-sandbox)｜只到 Sandbox / Template / Claim / WarmPool 与暂停恢复；另 [OpenSandbox README](https://github.com/opensandbox-group/OpenSandbox)：生命周期、执行、预热池（含 Redis 协调）、快照、空闲自动暂停、egress 契约，无会话层
  - 官方文档｜2026-12-28｜支持｜[Azure Container Registry retention policy](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-retention-policy)｜原句：A retention policy for untagged manifests is currently a preview feature of container registries with the Premium pricing plan
- **复核**：2026-12-28 确认——依据：[kubernetes-sigs/agent-sandbox README](https://github.com/kubernetes-sigs/agent-sandbox)、[OpenSandbox README](https://github.com/opensandbox-group/OpenSandbox)、[Azure Container Registry retention policy](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-retention-policy)

> 按出处拆：Kubernetes 提供 Pod、Job、标签（会话 ID 与应用 UID 是对账依据）、`Recreate`、`terminationGracePeriod` 与 containerd 提交 rootfs；AKS / Azure 提供 Kata 节点池、ACR（清理无 tag manifest 的保留策略要 Premium）、Workload Identity、Service Bus、PostgreSQL；社区提供 OpenSandbox 的 TTL、暂停恢复、commit Job、预热池与 SQLite。参考实现自己写了会话 API 与收件箱、状态机加副作用意图、执行器与启动围栏、Ephemeral / Durable 策略、checkpoint 编排、整轮重发还是等原快照的判断、每 15 秒的维护循环；安全沙箱实现只做到沙箱归属。PoC 补了从外往里的对账器与多副本执行器。会话层按六层看是接入、消息、应用、数据、元数据与配置、沙箱与基础设施，前五层都要自己设计。系列 10 的八层自建技术栈也是同一结论：越往上现成组件越只是底座，③ 会话控制面与 ⑥ 授权模型最重，因为只有它们要认识会话、终端用户和资源上的动作。


> 2026-12-28 复核补充：OpenSandbox 后来加了空闲自动暂停、Redis 协调的预热池和 egress 契约，仍然只到沙箱这一层；ACR 清理无 tag manifest 的保留策略仍是 Premium 档的预览功能。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 实现阅读 + 实测→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2c1c0810
- 2026-12-28 14:48｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[kubernetes-sigs/agen…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：agent-sandbox 与 OpenSandbox 都只到沙箱为止，ACR 保留策略仍是 Premium 档预览功能，结论成立；补 OpenSandbox 新能力｜校验 e2041e20
