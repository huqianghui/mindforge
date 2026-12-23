---
title: "Kata 改变了容量与调试的算法——资源账按 VM 规格先占住：内存 limit 定死 VM 大小（不写 limit 时 v1 给 512Mi VM 且 cgroup 无上限），小数 CPU 向上取整；kubelet 的 port-forward 不通"
id: kata-containers-c04
tags:
  - wiki
  - claim
---

### Claim: Kata 改变了容量与调试的算法——资源账按 VM 规格先占住：内存 limit 定死 VM 大小（不写 limit 时 v1 给 512Mi VM 且 cgroup 无上限），小数 CPU 向上取整；kubelet 的 port-forward 不通
- **ID**：kata-containers-c04
- **关于**：[[kata-containers]]、[[agent-sandbox]]
- **来源**：[[Agent基础设施系列09：AKS-Pod-Sandboxing]]、[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]、[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-12-21
- **最近核实**：2026-11-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列09：AKS-Pod-Sandboxing]]
  - 推断｜2026-11-27｜支持｜[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 官方文档｜2026-11-27｜支持｜[Pod sandboxing considerations on AKS](https://learn.microsoft.com/en-us/azure/aks/considerations-pod-sandboxing)
- **复核**：2026-12-21 合并——并入重复 Claim agent-sandbox-c03（已删除），保留本条

> limit 写 2.5 核，VM 分到 3 个 vCPU、cgroup 仍按 2.5 限；节点预留 = RuntimeClass CPU overhead + requests.cpu。文档自身有一处不一致：RuntimeClass 表说 v1 是"600Mi 固定"，参考用量表里 overhead 却从 16Mi 涨到 1Gi；实测是 600Mi 固定，2Gi 的 Pod 在节点上扣 2648Mi，以 `kubectl get runtimeclass` 看到的为准。

> 合并自 agent-sandbox-c03（2026-12-21）：VM 内存取自 pod 的 memory limit，跑 Chromium / pandas 易 OOM；写大了就一直被 VM 占着，不像 runc 按实际用量挤占；估节点能放多少沙箱要按 VM 粒度算。kubelet 的 port-forward 进宿主网络命名空间拨 127.0.0.1，服务在 guest VM 里，连接被拒——调试改 `kubectl exec`，正式访问走 router 或 Service。另：不支持 host network，Defender for Containers 不评估 Kata pod。验证隔离生效：沙箱里 `uname -r` 与节点 kernelVersion 不同。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 01fe2114
