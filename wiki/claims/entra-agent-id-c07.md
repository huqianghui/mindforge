---
title: "Blueprint Authentication 属 Entra OAuth 层，与 Azure RBAC 是两套授权体系"
id: entra-agent-id-c07
tags:
  - wiki
  - claim
---

### Claim: Blueprint Authentication 属 Entra OAuth 层，与 Azure RBAC 是两套授权体系
- **ID**：entra-agent-id-c07
- **关于**：[[entra-agent-id]]
- **来源**：[[Entra-Agent-ID的双层身份模型]]
- **首次出现**：2026-08-03
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **复核**：2026-11-07 确认——依据：[Agent identity concepts in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity)（agent identity 作为 service principal 另行分配 Azure RBAC）

> Azure 存在两套授权体系：Entra Authorization（OAuth Scope / Application Permission，管 Graph 与 Entra 对象 API）和 Azure RBAC（Role Assignment，管 ARM 资源）。Blueprint Authentication 完全属于认证层（Entra + OAuth），不是 RBAC；Agent Identity 拿 Token 访问 Storage/Key Vault/AKS 时才进入 RBAC 管辖，检查对象同样是 Agent Identity 而非 Blueprint。
