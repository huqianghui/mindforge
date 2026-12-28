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
- **关于关系**：[[aks-vs-aca-sandbox]] `belongs-to` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列11：AKS与ACA的沙箱选型]]
- **首次出现**：2026-11-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列11：AKS与ACA的沙箱选型]]
  - 官方文档｜2026-12-28｜支持｜[Reliability in Azure Container Apps Sandboxes](https://learn.microsoft.com/en-us/azure/reliability/reliability-container-apps-sandboxes)｜"doesn't offer an availability service-level agreement (SLA)"；不支持可用区；单区域服务
  - 官方文档｜2026-12-28｜限定｜[Identity | ACA Sandboxes docs](https://sandboxes.azure.com/docs/sandboxes/identity)｜身份挂在沙箱组上，组内沙箱继承；创建沙箱时可用 identitySettings 选择哪些身份在该沙箱内可取令牌，但身份本身仍是组级
  - 官方文档｜2026-12-28｜支持｜[Pod sandboxing with AKS](https://learn.microsoft.com/en-us/azure/aks/use-pod-sandboxing)｜每个沙箱化 Pod 跑在带独立 guest kernel 的轻量 VM 里
- **复核**：2026-12-28 确认——依据：[Reliability in Azure Container Apps Sandboxes](https://learn.microsoft.com/en-us/azure/reliability/reliability-container-apps-sandboxes)、[Identity | ACA Sandboxes docs](https://sandboxes.azure.com/docs/sandboxes/identity)、[Pod sandboxing with AKS](https://learn.microsoft.com/en-us/azure/aks/use-pod-sandboxing)

> 能力分层对照：隔离两边都现成；环境模板、分配预热、状态快照、回收、出站与凭据 ACA 现成、AKS 自建；身份粒度 AKS 可细到每个 Pod、ACA 身份挂在沙箱组上（可按沙箱选择哪些身份在内部可取令牌，但身份本身仍是组级）；可靠性 AKS 跟着集群走、ACA 无 SLA 无可用区单区域。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d4639b93
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜关于关系 aks-vs-aca-sandbox `part-of` agent-sand…→aks-vs-aca-sandbox `belongs-to` agent-s…｜不变｜关于关系随边改为 belongs-to｜校验 dda1cc6f
- 2026-12-28 16:18｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Reliability in Azure…；新增证据 官方文档/支持、官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：ACA 官方可靠性文档仍写"无 SLA、不支持可用区、单区域"，沙箱组身份组内共享；AKS Pod 沙箱化（Kata）与逐 Pod 工作负载身份仍成立。"上生产"这一判断以无 SLA 为依据，仍成立。｜校验 1c804a44
