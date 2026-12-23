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
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列11：AKS与ACA的沙箱选型]]

> 能力分层对照：隔离两边都现成；环境模板、分配预热、状态快照、回收、出站与凭据 ACA 现成、AKS 自建；身份粒度 AKS 可细到每个 Pod、ACA 组内共享；可靠性 AKS 跟着集群走、ACA 无 SLA 无可用区单区域。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d4639b93
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜关于关系 aks-vs-aca-sandbox `part-of` agent-sand…→aks-vs-aca-sandbox `belongs-to` agent-s…｜不变｜关于关系随边改为 belongs-to｜校验 dda1cc6f
