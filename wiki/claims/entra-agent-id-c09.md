---
title: "下游看到的身份有三种——平台身份、OBO 代表用户、Agent ID 每个 agent 各自的身份；真实平台三种同时存在，每个资源声明自己用哪一种"
id: entra-agent-id-c09
tags:
  - wiki
  - claim
---

### Claim: 下游看到的身份有三种——平台身份、OBO 代表用户、Agent ID 每个 agent 各自的身份；真实平台三种同时存在，每个资源声明自己用哪一种
- **ID**：entra-agent-id-c09
- **关于**：[[entra-agent-id]]
- **来源**：[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 平台身份：网关注入平台凭据，下游只知道"平台来调了"，审计里只有一个名字、也没法按用户本人权限判断。OBO：控制面拿用户令牌用 MSAL 做 on-behalf-of 换下游令牌，令牌里同时写 oid=用户本人、azp=代办的控制面应用，下游按用户权限判断、用户没有的 agent 也拿不到；控制面用 Pod 的 Workload Identity 联合令牌作客户端断言，没有任何 secret，下游预授权了控制面所以没有同意弹窗。Agent ID：oid 是每个 agent 各自的，可单独授权、审计、停用；而控制面 app-only 令牌的 oid 是控制面本身、所有 agent 共用。很多内部系统只认服务账号或 API key、不支持 OBO，只能退回平台身份 + 网关逐请求授权与审计交代用户是谁。默认用 OBO，下游不支持才退回平台身份；agent 多起来再上 Agent ID。实测。
