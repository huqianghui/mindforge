---
title: "同一个 agent 在网络层和资源层被两套身份识别——网络层的策略写在 SPIFFE 工作负载身份上，目的地授权看 Entra Agent ID 签的 token；Agent Grid 预览期两者没有关联"
id: workload-identity-c01
tags:
  - wiki
  - claim
---

### Claim: 同一个 agent 在网络层和资源层被两套身份识别——网络层的策略写在 SPIFFE 工作负载身份上，目的地授权看 Entra Agent ID 签的 token；Agent Grid 预览期两者没有关联
- **ID**：workload-identity-c01
- **关于**：[[workload-identity]]
- **来源**：[[Agent基础设施系列08：Agent-Grid的网络层管控]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> Agent Grid 签发的是它自己信任域下的 SPIFFE 身份。两套身份不关联，意味着网络层的放行与资源层的授权要分别配置和审计，上线前要先想清楚两者怎么对应。
