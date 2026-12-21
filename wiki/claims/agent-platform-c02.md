---
title: "在 AKS 上自建 agent platform，是在 agent runtime 外面再补定义注册、agent 网关与企业目录——开源组件各补一块（agent-sandbox / OpenSandbox、agentgateway、OpenFGA、kagent、Nacos、Dapr），controller 语义校验、会话控制面与\"协议到会话 API\"的适配要自己写"
id: agent-platform-c02
tags:
  - wiki
  - claim
---

### Claim: 在 AKS 上自建 agent platform，是在 agent runtime 外面再补定义注册、agent 网关与企业目录——开源组件各补一块（agent-sandbox / OpenSandbox、agentgateway、OpenFGA、kagent、Nacos、Dapr），controller 语义校验、会话控制面与"协议到会话 API"的适配要自己写
- **ID**：agent-platform-c02
- **关于**：[[agent-platform]]、[[ai-gateway]]、[[agent-runtime]]
- **关于关系**：[[ai-gateway]] `part-of` [[agent-platform]]
- **来源**：[[AKS-Agent-Runtime系列00：导读]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]、[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 按层摊开：隔离（AKS Kata）与沙箱编排（agent-sandbox / OpenSandbox）开源和 AKS 覆盖较好；会话控制面（Dapr、Service Bus、PostgreSQL 只是底座）与授权模型（OpenFGA、SPIFFE、Entra 只是底座）是最重的自研；agentgateway 一个项目分三套部署做 agent 网关、模型网关、出站网关（[[ai-gateway]]）；定义与注册用 kagent 或自定义 Agent CRD，跨集群再加 Nacos；企业目录与 agent 身份走 Entra Agent ID 并登记进 Agent 365。和托管 platform 的对照：Hosted Agent 已包了最费劲的执行与会话几块，自建只在三类场景下值得（[[foundry-agent-type-selection]]），代价是长期维护控制面（[[agent-runtime]]）。参考实现没有独立的 agent 网关和企业目录，这两块是系列里还没做完的部分。
