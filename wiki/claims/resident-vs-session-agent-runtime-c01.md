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
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验

> 常驻实例：StatefulSet 只允许 0 或 1 个副本，`volumeClaimTemplates` 一块 100Gi RWO 盘挂在 HOME，两条 `Retain`；Agent CRD 的 `suspended` 为 true 时缩到 0、去掉入口路由、PVC 保留，设回 false 后 Pod 重建挂回同一块盘，harness 从盘上读回会话。没有空闲自动暂停，只有显式暂停。会话调度：领预热 Pod 约 1.2 秒，一轮之后 checkpoint 31~41 秒，空闲到阈值再 commit 一次后删 Pod，回来时从镜像新建 Pod 9.5~11.2 秒、进程是新的。常驻省掉了快照与对账，代价是算力按人常驻、单副本只有健康源冷迁移、namespace 被删时 PVC 跟着删（"持久的 HOME 不是备份"）。装进 AKS 后核对：Kata 调度、资源请求、盘规格都与渲染结果一致。
