---
title: "令牌只在控制面与网关之间流转、沙箱里一张都没有——凭据代理按\"证书 → Pod → 会话 → owner\"链向令牌服务取该会话对下游的令牌，下游身份可以是平台、用户（OBO）或 agent 自己"
id: credential-out-of-sandbox-c04
tags:
  - wiki
  - claim
---

### Claim: 令牌只在控制面与网关之间流转、沙箱里一张都没有——凭据代理按"证书 → Pod → 会话 → owner"链向令牌服务取该会话对下游的令牌，下游身份可以是平台、用户（OBO）或 agent 自己
- **ID**：credential-out-of-sandbox-c04
- **关于**：[[credential-out-of-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]、[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
- **首次出现**：2026-11-13
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
  - 官方文档｜2026-12-28｜支持｜[Agentgateway v1.2.0 blog](https://agentgateway.dev/blog/2026-05-11-agentgateway-v1.2.0)｜后端外部授权可对每个上游调用令牌交换服务并放置返回的凭据
  - 官方文档｜2026-12-28｜支持｜[Agent Substrate egress-credential-injection](https://github.com/agent-substrate/substrate/blob/main/docs/guides/egress-credential-injection.md)｜网关可注入 actor JWT，或把它在 OAuth 2.0 令牌端点交换成访问令牌后注入
  - 推断｜2026-12-28｜限定｜[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]｜"证书 → Pod → 会话 → owner"链与 OBO 下游身份是自己的设计，未实现，官方来源只旁证网关侧能力
- **复核**：2026-12-28 确认——依据：[Agentgateway v1.2.0 blog](https://agentgateway.dev/blog/2026-05-11-agentgateway-v1.2.0)、[Agent Substrate egress-credential-injection](https://github.com/agent-substrate/substrate/blob/main/docs/guides/egress-credential-injection.md)、[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]

> 系列 04 的凭据代理返回固定的平台 token，下游审计里只有"平台来调了"。改法：会话 API 校验用户令牌、把 oid 记为会话 owner；控制面加令牌服务，按需做 OBO，refresh token 加密后按会话存状态库（用户令牌本身不落库）；凭据代理在授权通过后沿"证书 → Pod → 会话 → owner"向令牌服务要这个会话对下游的令牌；agent 自己的身份由 Agent 定义里的字段指向其 agent identity。harness 照常把请求发给 provider 的 Service 名，认证全部由网关完成。不支持 OBO 的下游退回平台身份 + 网关审计，所以每个资源要声明自己用哪种身份。身份层机制见 [[entra-agent-id]]。这是设计，未实现。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 02907e5c
- 2026-12-28 16:18｜/revalidate｜最近更新 2026-11-29→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[Agentgateway v1.2.0 …；新增证据 官方文档/支持、官方文档/支持、推断/限定｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：这是自己的设计；其依赖的"网关在选定后端后调令牌交换服务、按后端放置凭据"已有 agentgateway v1.2.0 官方支持，Agent Substrate 也官方支持"网关用 actor JWT 做 OAuth 令牌交换后注入"，设计思路有外部旁证；但设计本身仍未实现，不应当作产品事实。｜校验 b7ccd366
