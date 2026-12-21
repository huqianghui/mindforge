---
title: "blueprint 与 tenant 有两个互相独立的维度——能用在哪些 tenant（single / multitenant），以及每个 tenant 里派生几个 Agent ID（single / multi-instance）；instance 指身份实例，不是运行副本"
id: entra-agent-id-c13
tags:
  - wiki
  - claim
---

### Claim: blueprint 与 tenant 有两个互相独立的维度——能用在哪些 tenant（single / multitenant），以及每个 tenant 里派生几个 Agent ID（single / multi-instance）；instance 指身份实例，不是运行副本
- **ID**：entra-agent-id-c13
- **关于**：[[entra-agent-id]]
- **来源**：[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> multi-instance 靠 blueprint principal 模拟子身份拿 token，single-instance 直接用共享的 client ID；模拟能力本身就是安全边界，能用 blueprint 凭据的代码就能以任何子身份行事。
