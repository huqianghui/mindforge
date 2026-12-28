---
title: "两种形态的根本分歧是\"状态跟着谁走\"——常驻实例的状态就是一块 RWO HOME 盘，会话调度的状态是一串快照加状态库"
id: resident-vs-session-agent-runtime-c01
tags:
  - wiki
  - claim
---

### Claim: 两种形态的根本分歧是"状态跟着谁走"——常驻实例的状态就是一块 RWO HOME 盘，会话调度的状态是一串快照加状态库
- **ID**：resident-vs-session-agent-runtime-c01
- **关于**：[[resident-vs-session-agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]、[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
  - 官方文档｜2026-12-28｜支持｜[StatefulSets | Kubernetes](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/)｜persistentVolumeClaimRetentionPolicy 默认 Retain，Pod 被替换时沿用已有 PVC，对应"缩到 0 后设回 false，Pod 重建挂回同一块盘"
- **复核**：2026-12-28 确认——依据：[StatefulSets | Kubernetes](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/)

> 常驻实例：StatefulSet 只允许 0 或 1 个副本，`volumeClaimTemplates` 一块 100Gi RWO 盘挂在 HOME，两条 `Retain`；Agent CRD 的 `suspended` 为 true 时缩到 0、去掉入口路由、PVC 保留，设回 false 后 Pod 重建挂回同一块盘，harness 从盘上读回会话。没有空闲自动暂停，只有显式暂停。会话调度：领预热 Pod 约 1.2 秒，一轮之后 checkpoint 31~41 秒，空闲到阈值再 commit 一次后删 Pod，回来时从镜像新建 Pod 9.5~11.2 秒、进程是新的。常驻省掉了快照与对账，代价是算力按人常驻、单副本只有健康源冷迁移、namespace 被删时 PVC 跟着删（"持久的 HOME 不是备份"）。装进 AKS 后核对：Kata 调度、资源请求、盘规格都与渲染结果一致。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 849870ed
- 2026-12-28 15:39｜/revalidate｜最近更新 2026-11-29→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 确认——依据：[StatefulSets | Kuber…；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Kubernetes 官方文档支持常驻形态的机制（缩容不删 PVC 且默认 Retain、替换 Pod 沿用同一 PVC）；数字（1.2 秒、31~41 秒、9.5~11.2 秒）与"namespace 删则 PVC 删"来自 PoC 实测，库内文章自 11-24 起无变更，未被推翻。｜校验 889d9605
