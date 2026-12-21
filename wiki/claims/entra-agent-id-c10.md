---
title: "Entra 会给租户里任何应用签发以你的 API 为 audience 的 app-only 令牌——未分配任何角色也照样签发，只校验 aud 的 API 谁都能调，必须同时看 scp 或 roles"
id: entra-agent-id-c10
tags:
  - wiki
  - claim
---

### Claim: Entra 会给租户里任何应用签发以你的 API 为 audience 的 app-only 令牌——未分配任何角色也照样签发，只校验 aud 的 API 谁都能调，必须同时看 scp 或 roles
- **ID**：entra-agent-id-c10
- **关于**：[[entra-agent-id]]
- **来源**：[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **置信度**：0.85
- **状态**：active

> 控制面应用用 client credentials 拿下游 API 的令牌，预期因下游没给它任何应用角色而失败，结果照样签发：`idtyp=app`、无 `scp`、无 `roles`、有效期 1445 分钟。授权必须同时看 `scp`（委托）或 `roles`（应用）。这条与 agent 无关，是通用的 Entra 安全事实，但 agent 平台会让一个 API 的调用方一下子多出很多来。实测。
