---
title: "Agent Identity 是无自有凭据的特殊 service principal——FIC-only 认证、始终单租户（适用范围：multi-instance 模式）"
id: entra-agent-id-c02
tags:
  - wiki
  - claim
---

### Claim: Agent Identity 是无自有凭据的特殊 service principal——FIC-only 认证、始终单租户（适用范围：multi-instance 模式）
- **ID**：entra-agent-id-c02
- **关于**：[[entra-agent-id]]
- **来源**：[[Entra-Agent-ID的双层身份模型]]、[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **首次出现**：2026-08-03
- **最近更新**：2026-11-29
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Agent identities in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-identities)
  - 推断｜2026-08-03｜支持｜[[Entra-Agent-ID的双层身份模型]]
  - 推断｜2026-08-03｜支持｜[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **复核**：2026-11-07 确认——依据：[Agent identities in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-identities)（无自有凭据、只经 blueprint 签发的 FIC 认证、单租户；blueprint 可多租户）

> 官方明确 "Credentials do not reside on the agent identity"——Agent Identity 只能通过 Blueprint 签发的 FIC 认证；独立拥有 Object ID、Permissions、Sign-in/Audit Log、Owner/Sponsor 与生命周期。Agent Identity 始终单租户，而 Blueprint 可配置 multitenant（发布到其他租户后创建租户本地的 Agent Identity）。自治型 Agent 以 agent identity 获取 app token，交互型携带用户 token 走 on-behalf。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 03f507ab
