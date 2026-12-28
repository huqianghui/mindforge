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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[workload-identity-c01]] 同一个 agent 在网络层和资源层被两套身份识别——网络层的策略写在 SPIFFE 工作负载身份上，目的地授权看 Entra Agent ID 签的 token；Agent Grid 预览期两者没有关联（可用 · active）
- [[workload-identity-c02]] SPIFFE / SPIRE 是 agent 工作负载身份的主流底座之一——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent，AWS 走自有身份目录（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[ai-gateway-c12]] Agent Grid 把 agent 当不可信的内部人、在沙箱外按身份管出站——短期 SPIFFE 证书走 mTLS，五类策略首条命中，对成员配了任一过滤策略其余流量即默认拒绝（可用 · active）
- [[entra-agent-id-c04]] 1:N 工厂模型的六层设计动机——本质是大规模 Agent 的 Workload Identity 治理，不是新 App（待验证 · active）
- [[entra-agent-id-c08]] agent 身份的另一种实现——Agent Substrate 给每个 actor 一张短期 SPIFFE 证书、身份由运行时投射而非从环境变量读（可用 · active）

**说明本页关联的 Claim**

- [[ai-gateway]] `uses` 本页：[[ai-gateway-c12]]
- [[entra-agent-id]] `is-a` 本页：[[entra-agent-id-c04]]、[[entra-agent-id-c08]]、[[workload-identity-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 2 条：确认 1（c01）、降级 1（c02）
- 2026-11-29：新建（harvest 11-26 建议 🟡，本次裁决建页）。已有的相关 Claim 不搬动、只作关联：出站网关凭证书 SAN 认身份见 [[credential-out-of-sandbox]]，Agent Substrate 每 actor 一张 SPIFFE 证书见 [[entra-agent-id]]，Agent Grid 的策略模型见 [[ai-gateway]]。

## 关联概念

- [[agent-runtime]] — `part-of` 治理平面里认工作负载的那一层

## 来源日记

- [[Agent基础设施系列08：Agent-Grid的网络层管控]] — Workload identity 对象、两套身份未关联
- [[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]] — Google Agent Gateway 每 agent 一个 SPIFFE ID
- [[Agent基础设施系列05：完整Agent方案的三条路线]] — 开源身份积木
- [[Agent基础设施系列03：kagent与Agent-Substrate]] — Substrate 每 actor 一张 SPIFFE 证书
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] — 出站网关凭 Pod 证书认身份

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 workload-identity `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 a63f3a5c
- 2026-12-25 13:41｜人工（/edge-claims 确认）｜去掉关系 workload-identity `contrasts` entra-agent-id｜—｜退役关系 [[workload-identity]] `contrasts` [[entra-agent-id]]：用户 2026-12-25 定两者是 is-a 不是对比；原支撑 Claim entra-agent-id-c04/c08 已改挂 is-a 边｜校验 132e48f1
