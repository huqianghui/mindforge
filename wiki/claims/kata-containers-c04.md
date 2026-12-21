---
title: "Kata 的资源账按 VM 规格先占住——内存 limit 定死 VM 大小，小数 CPU 向上取整，不写 limit 时 v1 给 512Mi VM 且 cgroup 无上限"
id: kata-containers-c04
tags:
  - wiki
  - claim
---

### Claim: Kata 的资源账按 VM 规格先占住——内存 limit 定死 VM 大小，小数 CPU 向上取整，不写 limit 时 v1 给 512Mi VM 且 cgroup 无上限
- **ID**：kata-containers-c04
- **关于**：[[kata-containers]]
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]、[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active
- **支持**：[[agent-sandbox-c03]] — 近重复：Kata 资源账按 VM 规格先占住，本条更新更全（含 v1/v2 区分）

> limit 写 2.5 核，VM 分到 3 个 vCPU、cgroup 仍按 2.5 限；节点预留 = RuntimeClass CPU overhead + requests.cpu。文档自身有一处不一致：RuntimeClass 表说 v1 是"600Mi 固定"，参考用量表里 overhead 却从 16Mi 涨到 1Gi；实测是 600Mi 固定，2Gi 的 Pod 在节点上扣 2648Mi，以 `kubectl get runtimeclass` 看到的为准。
