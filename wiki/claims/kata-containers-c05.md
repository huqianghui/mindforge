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
- **关于关系**：[[kata-containers]] `contrasts` [[aca-sandboxes]]；[[aca-sandboxes]] `contrasts` [[kata-containers]]
- **来源**：[[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]、[[Agent基础设施系列11：AKS与ACA的沙箱选型]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> AKS 侧 `configuration.toml` 里 hypervisor 是 `/usr/bin/cloud-hypervisor`，宿主跑在 Microsoft Hypervisor 的 root partition 上；ACA 文档没写 VMM，但建快照时 API 返回 `"vmmType": "cloudhypervisor"`。所以选型不该在隔离强度上分高下，差别在 VM 之上能做什么（见 [[aks-vs-aca-sandbox]]）。正式安全评审时 ACA 一侧仍以微软书面说明为准。
