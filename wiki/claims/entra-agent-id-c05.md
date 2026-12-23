---
title: "Foundry 身份创建时序——当前对象模型下创建 agent 即建专属 blueprint 与身份；共享项目身份只留给旧模型的 agent，发布后 RBAC 不继承"
id: entra-agent-id-c05
tags:
  - wiki
  - claim
---

### Claim: Foundry 身份创建时序——当前对象模型下创建 agent 即建专属 blueprint 与身份；共享项目身份只留给旧模型的 agent，发布后 RBAC 不继承
- **ID**：entra-agent-id-c05
- **关于**：[[entra-agent-id]]
- **来源**：[[Entra-Agent-ID的双层身份模型]]（第六节，官方 Foundry agent-identity 概念文档 2026-07-31 版）
- **首次出现**：2026-08-04
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Agent identity concepts in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/concepts/agent-identity)
  - 推断｜2026-08-04｜支持｜[[Entra-Agent-ID的双层身份模型]]
- **复核**：2026-11-24 修订——依据：[Agent identity concepts in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/concepts/agent-identity)："In the current agent object model, creating an agent provisions a unique agent blueprint and the identity for its default instance"（11-22 loop-revalidate 取证，用户裁决写回）

> **修订说明（2026-11-24 修订）**：在当前的 agent 对象模型下，创建 agent 就会为它建一个专属 blueprint 和默认实例的身份，不再等到 publish；项目级共享身份只留给旧的 Agent Application 发布模型下的 agent。下面"publish 才建专属对"的时序属于旧模型，保留作历史。RBAC 不继承、version 不等于 identity、`identity.principalId` 不是 agent 身份这几条易错点不受影响。
>
> 旧模型的时序（原记录）：创建项目**不建**任何身份对象；项目内**第一个** agent 触发创建项目级共享 blueprint + agent identity 对；后续未发布 agent 复用共享身份；**publish** 才创建绑定 agent application 资源的专属对。publish 后 **RBAC 不继承**——新 `agentIdentityId` 必须重新授权。version ≠ identity：身份绑 agent application，v1/v2 共享同一身份（且微软 Q&A 承认文档未硬承诺版本更新时身份持续性）。查看入口：项目/agent application 资源的 Azure portal JSON View（`properties.agentIdentity`），租户全量在 Entra admin center → Agent ID。易错点：项目 JSON 的 `identity.principalId` 是 SystemAssigned managed identity（FIC 锚点），不是 agent 身份，RBAC 要授给 `agentIdentityId`。

> **2026-11-07 修订**：“未发布 agent 共享项目身份、发布后换专属身份且 RBAC 要重新分配”仍是文档原意；但文档注明这是 Agent Application 发布模型下的行为，发布体验正在迁往新的 agent object model（新 agent endpoint 与发布方式），新模型下的创建时序要另查迁移文档。Foundry RBAC 角色已改名（Azure AI User → Foundry User 等，role ID 不变）。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 eb7b8e2a
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 8bfec859
