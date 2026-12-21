---
title: "ACA 是 Azure 上产品化程度最高的 agent 沙箱、AKS 是可控程度最高的——把\"产品完整度\"和\"可靠性与治理\"分开看，前者 ACA 领先，后者 ACA 还不能直接上生产"
id: aks-vs-aca-sandbox-c01
tags:
  - wiki
  - claim
---

### Claim: ACA 是 Azure 上产品化程度最高的 agent 沙箱、AKS 是可控程度最高的——把"产品完整度"和"可靠性与治理"分开看，前者 ACA 领先，后者 ACA 还不能直接上生产
- **ID**：aks-vs-aca-sandbox-c01
- **关于**：[[aks-vs-aca-sandbox]]、[[agent-sandbox]]
- **关于关系**：[[aks-vs-aca-sandbox]] `part-of` [[agent-sandbox]]；[[agent-sandbox]] `part-of` [[aks-vs-aca-sandbox]]
- **来源**：[[Agent基础设施系列11：AKS与ACA的沙箱选型]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 能力分层对照：隔离两边都现成；环境模板、分配预热、状态快照、回收、出站与凭据 ACA 现成、AKS 自建；身份粒度 AKS 可细到每个 Pod、ACA 组内共享；可靠性 AKS 跟着集群走、ACA 无 SLA 无可用区单区域。
