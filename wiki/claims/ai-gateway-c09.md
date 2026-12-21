---
title: "LiteLLM 的 Agents 是 A2A 注册表加调用代理，不是 runtime 里跑着的 agent 工作负载——要用就从 CRD 同步过去，不在控制台手工登记"
id: ai-gateway-c09
tags:
  - wiki
  - claim
---

### Claim: LiteLLM 的 Agents 是 A2A 注册表加调用代理，不是 runtime 里跑着的 agent 工作负载——要用就从 CRD 同步过去，不在控制台手工登记
- **ID**：ai-gateway-c09
- **关于**：[[ai-gateway]]、[[a2a-protocol]]
- **关于关系**：[[ai-gateway]] `uses` [[a2a-protocol]]
- **来源**：[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
- **首次出现**：2026-11-17
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验

> LiteLLM 的 Agents 模块用 A2A Agent Card 登记外部 agent，客户端按 A2A 调 LiteLLM 再转发，按 agent 记用量、提供 kill switch、可绑定 Entra 应用身份——对应三种角色里的 agent 网关。常驻实现的 Agent 是一个 Pod + HOME 盘 + 一把 key，对外是 Web 界面和 OpenAI 兼容接口；集群上查到 operator 不往注册表写任何东西、注册数为 0，ingress 也没暴露 A2A 端点。手工登记会出现两份互不知道对方的 Agent 清单；Guardrails、MCP 网关、Tool Policies 同样按"能力复用、配置来源仍是 CRD"接入。
