---
title: "SPIFFE / SPIRE 是 agent 工作负载身份的主流底座之一——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent，AWS 走自有身份目录"
id: workload-identity-c02
tags:
  - wiki
  - claim
---

### Claim: SPIFFE / SPIRE 是 agent 工作负载身份的主流底座之一——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent，AWS 走自有身份目录
- **ID**：workload-identity-c02
- **关于**：[[workload-identity]]、[[entra-agent-id]]
- **关于关系**：[[entra-agent-id]] `is-a` [[workload-identity]]
- **来源**：[[Agent基础设施系列08：Agent-Grid的网络层管控]]、[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]、[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[Agent基础设施系列08：Agent-Grid的网络层管控]]
  - 推断｜2026-11-25｜支持｜[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]
  - 推断｜2026-11-25｜支持｜[[Agent基础设施系列05：完整Agent方案的三条路线]]
  - 官方文档｜2026-12-28｜支持｜[What is Azure Agent Grid?](https://learn.microsoft.com/en-us/azure/agent-grid/overview)｜SPIFFE for workload identity and mTLS for transport
  - 官方文档｜2026-12-28｜支持｜[Context-Aware Access agent security](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security.md.txt)｜每个 agent 部署时自动分配遵循 SPIFFE 的唯一身份；网关终止 mTLS 时用 DPoP
  - 官方文档｜2026-12-28｜支持｜[Keycloak Federated client authentication](https://www.keycloak.org/2026/01/federated-client-authentication)｜Keycloak 原生支持 SPIFFE 作为联合客户端认证来源
  - 官方文档｜2026-12-28｜限定｜[Amazon Bedrock AgentCore 身份目录](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agent-identity-directory.html)｜AWS 的 agent 身份是账户内 workload identity 目录，不是 SPIFFE ID，故"共识"不成立
- **复核**：2026-12-28 降级——依据：[What is Azure Agent Grid?](https://learn.microsoft.com/en-us/azure/agent-grid/overview)、[Context-Aware Access agent security](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security.md.txt)、[Keycloak Federated client authentication](https://www.keycloak.org/2026/01/federated-client-authentication)

> **原论断**：SPIFFE / SPIRE 已是 agent 工作负载身份的共识底座——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent
>
> **修订说明（2026-12-28 修订）**：原标题说 SPIFFE / SPIRE 是"共识底座"。微软 Agent Grid 与 Google Agent Gateway 的网络层身份都用 SPIFFE，但 AWS Bedrock AgentCore 用账户内的 workload identity 目录，不是 SPIFFE ID；微软资源层的 Entra Agent ID 也不是。"共识"改为"主流之一"。
>
> 以下为原记录：
>
> Google 的 Agent Gateway 给每个 agent 一个 SPIFFE ID，默认用 mTLS 和 DPoP 做端到端认证；AWS Bedrock AgentCore 则用自己的 workload identity 目录，不走 SPIFFE ID；开源第四类方案身份用 SPIFFE/SPIRE 加 Keycloak。它解决"这个 agent 是谁"，不解决"谁对它负责、何时退役"，后者是目录身份（见 [[entra-agent-id]]）的事。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ff0ad565
- 2026-12-25 13:39｜/edge-claims｜关于关系 （无）→entra-agent-id `is-a` workload-identity｜不变｜边 Claim 归位：论断说明 [[entra-agent-id]] `is-a` [[workload-identity]]（2026-12-25 用户确认按预判写回）｜校验 8e4c5a1d
- 2026-12-28 15:38｜/revalidate｜论断 SPIFFE / SPIRE 已是 agent 工作负载身份的共识底座——微软…→SPIFFE / SPIRE 是 agent 工作负载身份的主流底座之一——微…；最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 降级——依据：[What is Azure Agent …；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜降级：微软、Google、开源三个具体论断都核到了，但"共识底座"说过头——AWS Bedrock AgentCore 用自己的 workload identity directory（ARN 标识），微软的 Entra Agent ID 本身也不是 SPIFFE。｜校验 6a6555c0
