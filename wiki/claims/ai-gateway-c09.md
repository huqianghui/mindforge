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
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
  - 官方文档｜2026-12-27｜支持｜[Agent Gateway (A2A Protocol)（LiteLLM）](https://docs.litellm.ai/docs/a2a)｜按 A2A 登记并调用 agent，控制哪些 team / key 能调、按 agent 记花费，可通过 Agent Identity 接 Okta 或 Microsoft Entra；集群内 operator 不写注册表是本人观察，本轮未重测
- **复核**：2026-12-27 确认——依据：[Agent Gateway (A2A Protocol)（LiteLLM）](https://docs.litellm.ai/docs/a2a)

> LiteLLM 的 Agents 模块用 A2A Agent Card 登记外部 agent，客户端按 A2A 调 LiteLLM 再转发，按 agent 记用量、提供 kill switch、可绑定 Entra 应用身份——对应三种角色里的 agent 网关。常驻实现的 Agent 是一个 Pod + HOME 盘 + 一把 key，对外是 Web 界面和 OpenAI 兼容接口；集群上查到 operator 不往注册表写任何东西、注册数为 0，ingress 也没暴露 A2A 端点。手工登记会出现两份互不知道对方的 Agent 清单；Guardrails、MCP 网关、Tool Policies 同样按"能力复用、配置来源仍是 CRD"接入。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 27e79fd8
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-11-29→2026-12-27；复核 （无）→2026-12-27 确认——依据：[Agent Gateway (A2A P…；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 62900b25
