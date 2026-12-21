---
title: "A2A 代理改写卡片地址可能只改一半，外部令牌默认透传——用作 agent 网关时，卡片要从源头只写网关地址、外部令牌在网关终结"
id: ai-gateway-c05
tags:
  - wiki
  - claim
---

### Claim: A2A 代理改写卡片地址可能只改一半，外部令牌默认透传——用作 agent 网关时，卡片要从源头只写网关地址、外部令牌在网关终结
- **ID**：ai-gateway-c05
- **关于**：[[ai-gateway]]、[[a2a-protocol]]
- **关于关系**：[[ai-gateway]] `uses` [[a2a-protocol]]
- **来源**：[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **置信度**：0.75
- **状态**：active

> 本机实测：经网关拉到的 Agent Card，A2A 1.x 的 supportedInterfaces[0].url 被改写为网关地址，旧版顶层 url 仍是 agent 直连地址，读旧字段的调用方会绕过网关；客户端 Authorization 头原样转给后端 agent。日志能识别 a2a.method 与调用结果，转发约 3 毫秒。单一实现、单一版本的观察。
