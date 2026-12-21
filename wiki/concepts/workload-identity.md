---
title: "Workload Identity"
created: "2026-11-29"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - agent-identity
  - spiffe
  - zero-trust
  - mtls
aliases:
  - "工作负载身份"
  - "SPIFFE"
  - "SVID"
related:
  - "[[entra-agent-id]]"
  - "[[ai-gateway]]"
  - "[[credential-out-of-sandbox]]"
  - "[[agent-runtime]]"
---

# Workload Identity（工作负载身份）

## 摘要

工作负载身份是给一段运行中的程序（而不是给人或给目录里的应用对象）签发的、短期且可证明的身份。SPIFFE 是它的事实标准：工作负载拿到一张短期 X.509 证书（SVID），里面带着它的 SPIFFE ID，彼此用 mTLS 认证。SPIRE 是 CNCF 毕业的参考实现。

在 agent 基础设施里，它是网络层认人的那一套：出站网关凭 Pod 证书认身份而不认请求头，Agent Substrate 给每个 actor 一张证书，Agent Grid 的策略写在 SPIFFE ID 上。它和 Entra Agent ID 这类目录身份管的是不同层——前者回答"这条连接是谁发起的"，后者回答"这个 agent 在资源上被授权做什么、谁对它负责"。

## Claims

### Claim: 同一个 agent 在网络层和资源层被两套身份识别——网络层的策略写在 SPIFFE 工作负载身份上，目的地授权看 Entra Agent ID 签的 token；Agent Grid 预览期两者没有关联
- **ID**：workload-identity-c01
- **来源**：[[Agent基础设施系列08：Agent-Grid的网络层管控]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> Agent Grid 签发的是它自己信任域下的 SPIFFE 身份。两套身份不关联，意味着网络层的放行与资源层的授权要分别配置和审计，上线前要先想清楚两者怎么对应。

### Claim: SPIFFE / SPIRE 已是 agent 工作负载身份的共识底座——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent
- **ID**：workload-identity-c02
- **来源**：[[Agent基础设施系列08：Agent-Grid的网络层管控]]、[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]、[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> Google 的 Agent Gateway 给每个 agent 一个 SPIFFE ID，默认用 mTLS 和 DPoP 做端到端认证；开源第四类方案身份用 SPIFFE/SPIRE 加 Keycloak。它解决"这个 agent 是谁"，不解决"谁对它负责、何时退役"，后者是目录身份（见 [[entra-agent-id]]）的事。

## 冲突与演进

- 2026-11-29：新建（harvest 11-26 建议 🟡，本次裁决建页）。已有的相关 Claim 不搬动、只作关联：出站网关凭证书 SAN 认身份见 [[credential-out-of-sandbox]]，Agent Substrate 每 actor 一张 SPIFFE 证书见 [[entra-agent-id]]，Agent Grid 的策略模型见 [[ai-gateway]]。

## 关联概念

- [[agent-runtime]] — `part-of` 治理平面里认工作负载的那一层
- [[entra-agent-id]] — `contrasts` 网络层的工作负载身份 vs 目录里的 agent 身份

## 来源日记

- [[Agent基础设施系列08：Agent-Grid的网络层管控]] — Workload identity 对象、两套身份未关联
- [[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]] — Google Agent Gateway 每 agent 一个 SPIFFE ID
- [[Agent基础设施系列05：完整Agent方案的三条路线]] — 开源身份积木
- [[Agent基础设施系列03：kagent与Agent-Substrate]] — Substrate 每 actor 一张 SPIFFE 证书
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] — 出站网关凭 Pod 证书认身份
