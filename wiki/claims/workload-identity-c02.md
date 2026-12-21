---
title: "SPIFFE / SPIRE 已是 agent 工作负载身份的共识底座——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent"
id: workload-identity-c02
tags:
  - wiki
  - claim
---

### Claim: SPIFFE / SPIRE 已是 agent 工作负载身份的共识底座——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent
- **ID**：workload-identity-c02
- **关于**：[[workload-identity]]、[[entra-agent-id]]
- **来源**：[[Agent基础设施系列08：Agent-Grid的网络层管控]]、[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]、[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> Google 的 Agent Gateway 给每个 agent 一个 SPIFFE ID，默认用 mTLS 和 DPoP 做端到端认证；开源第四类方案身份用 SPIFFE/SPIRE 加 Keycloak。它解决"这个 agent 是谁"，不解决"谁对它负责、何时退役"，后者是目录身份（见 [[entra-agent-id]]）的事。
