---
title: "AKS 上的 Kata 用 Cloud Hypervisor 作 VMM——和 ACA Sandboxes 快照元数据里的 vmmType 是同一个，两边的墙同一量级"
id: kata-containers-c05
tags:
  - wiki
  - claim
---

### Claim: AKS 上的 Kata 用 Cloud Hypervisor 作 VMM——和 ACA Sandboxes 快照元数据里的 vmmType 是同一个，两边的墙同一量级
- **ID**：kata-containers-c05
- **关于**：[[kata-containers]]、[[aca-sandboxes]]
- **关于关系**：[[aca-sandboxes]] `contrasts` [[kata-containers]]
- **来源**：[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]、[[Agent基础设施系列11：AKS与ACA的沙箱选型]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **最近核实**：2026-11-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列11：AKS与ACA的沙箱选型]]
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
  - 官方文档｜2026-11-27｜支持｜[Overview of Pod sandboxing in AKS](https://learn.microsoft.com/en-us/azure/aks/concepts-pod-sandboxing)
  - 官方文档｜2026-11-27｜支持｜[Cloud Hypervisor](https://github.com/cloud-hypervisor/cloud-hypervisor)

> AKS 侧 `configuration.toml` 里 hypervisor 是 `/usr/bin/cloud-hypervisor`，宿主跑在 Microsoft Hypervisor 的 root partition 上；ACA 文档没写 VMM，但建快照时 API 返回 `"vmmType": "cloudhypervisor"`。所以选型不该在隔离强度上分高下，差别在 VM 之上能做什么（见 [[aks-vs-aca-sandbox]]）。正式安全评审时 ACA 一侧仍以微软书面说明为准。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持、官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 86790b99
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 kata-containers `contrasts` aca-sandbox…→aca-sandboxes `contrasts` kata-containe…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 88f8658f
