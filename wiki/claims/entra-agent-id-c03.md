---
title: "完整 Token 流程三阶段——认证走 Blueprint，中间有代表资格检查，资源授权基于 Agent Identity"
id: entra-agent-id-c03
tags:
  - wiki
  - claim
---

### Claim: 完整 Token 流程三阶段——认证走 Blueprint，中间有代表资格检查，资源授权基于 Agent Identity
- **ID**：entra-agent-id-c03
- **关于**：[[entra-agent-id]]
- **来源**：[[Entra-Agent-ID的双层身份模型]]、[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
- **首次出现**：2026-08-03
- **最近更新**：2026-11-29
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Authenticate and acquire tokens for autonomous agents](https://learn.microsoft.com/en-us/entra/agent-id/autonomous-agent-authentication-authorization-flow)
  - 推断｜2026-08-03｜支持｜[[Entra-Agent-ID的双层身份模型]]
  - 推断｜2026-08-03｜支持｜[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
- **复核**：2026-11-07 确认——依据：[Authenticate and acquire tokens for autonomous agents](https://learn.microsoft.com/en-us/entra/agent-id/autonomous-agent-authentication-authorization-flow)（blueprint token 带 fmi_path → agent identity token → agent user token）；2026-11-14 实测佐证（见下方"两步换令牌"Claim），0.8 → 0.85

> ① Blueprint Authentication：Blueprint 用自己的凭据向 Entra 认证（协议层就是 OAuth Client Credential Flow，Foundry 文档 "Agent Service presents the blueprint's OAuth credentials" 即指此）；② Entra 内部检查该 Blueprint 是否有资格代表目标 Agent Identity，通过才签发 Token（sub = Agent Identity）；③ 资源服务器按 Agent Identity 持有的 Permissions/Roles/Scopes 做访问授权。容易漏掉的是阶段②——"授权"实际有两种，通常说的"真正授权"指阶段③。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 917c998c
