---
title: "开源有 agent 身份的积木，缺的是\"agent 作为目录一等对象\"的生命周期治理——能回答这个 agent 是谁、替谁做事，回答不了谁对它负责、何时退役、风险多高"
id: entra-agent-id-c17
tags:
  - wiki
  - claim
---

### Claim: 开源有 agent 身份的积木，缺的是"agent 作为目录一等对象"的生命周期治理——能回答这个 agent 是谁、替谁做事，回答不了谁对它负责、何时退役、风险多高
- **ID**：entra-agent-id-c17
- **关于**：[[entra-agent-id]]
- **来源**：[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 积木：SPIFFE/SPIRE 给工作负载短期可证明身份，Keycloak 把 agent 当 OAuth client 并支持令牌交换，agentgateway 支持 RFC 8693、RFC 7523 与 Cross App Access；缺的是 blueprint 派生多个 agent identity 的父子关系、owner 与 sponsor 的问责链、按风险触发的 Conditional Access。标准层面 IETF WIMSE 附近的草案到 2026 年 9 月前后才开始被采纳。
