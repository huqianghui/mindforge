---
title: "在 AKS 上自建 agent platform，是在 agent runtime 外面再补定义注册、agent 网关与企业目录——开源组件各补一块（agent-sandbox / OpenSandbox、agentgateway、OpenFGA、kagent、Nacos、Dapr），controller 语义校验、会话控制面与\"协议到会话 API\"的适配要自己写"
id: agent-platform-c02
tags:
  - wiki
  - claim
---

### Claim: 在 AKS 上自建 agent platform，是在 agent runtime 外面再补定义注册、agent 网关与企业目录——开源组件各补一块（agent-sandbox / OpenSandbox、agentgateway、OpenFGA、kagent、Nacos、Dapr），controller 语义校验、会话控制面与"协议到会话 API"的适配要自己写
- **ID**：agent-platform-c02
- **关于**：[[agent-platform]]、[[ai-gateway]]、[[agent-runtime]]、[[agent-sandbox]]
- **关于关系**：[[ai-gateway]] `part-of` [[agent-platform]]；[[agent-runtime]] `contrasts` [[agent-platform]]；[[agent-sandbox]] `part-of` [[agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列00：导读]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]、[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列00：导读]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
  - 官方文档｜2026-12-28｜支持｜[kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox)｜Sandbox CRD 与控制器做沙箱编排，底层隔离交给 gVisor、Kata
  - 官方文档｜2026-12-28｜支持｜[kagent-dev/kagent](https://github.com/kagent-dev/kagent)｜CNCF 项目，声明式 agent、控制器暴露 gRPC、A2A、MCP
  - 官方文档｜2026-12-28｜限定｜[Microsoft Foundry Blog](https://devblogs.microsoft.com/foundry)｜Hosted agents 可部署到自有 AKS 集群（公开预览），"自建 vs 托管"的边界随之变化
  - 官方文档｜2026-12-28｜支持｜[Pod sandboxing with AKS](https://learn.microsoft.com/en-us/azure/aks/use-pod-sandboxing)｜AKS Kata 隔离 kata-vm-isolation 已 GA
- **复核**：2026-12-28 修订——依据：[kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox)、[kagent-dev/kagent](https://github.com/kagent-dev/kagent)、[Microsoft Foundry Blog](https://devblogs.microsoft.com/foundry)

> 按层摊开：隔离（AKS Kata）与沙箱编排（agent-sandbox / OpenSandbox）开源和 AKS 覆盖较好；会话控制面（Dapr、Service Bus、PostgreSQL 只是底座）与授权模型（OpenFGA、SPIFFE、Entra 只是底座）是最重的自研；agentgateway 一个项目分三套部署做 agent 网关、模型网关、出站网关（[[ai-gateway]]）；定义与注册用 kagent 或自定义 Agent CRD，跨集群再加 Nacos；企业目录与 agent 身份走 Entra Agent ID 并登记进 Agent 365。和托管 platform 的对照：Hosted Agent 已包了最费劲的执行与会话几块，自建只在三类场景下值得（[[foundry-agent-type-selection]]），代价是长期维护控制面（[[agent-runtime]]）；折中路线是把 Hosted Agent 部署到自有 AKS 集群（预览，Foundry 仍管理与调用，算力在自己集群）。参考实现没有独立的 agent 网关和企业目录，这两块是系列里还没做完的部分。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6613e2d3
- 2026-12-25 14:23｜/edge-claims｜关于 agent-platform、ai-gateway、agent-runtime→agent-platform、ai-gateway、agent-runtime…；关于关系 ai-gateway `part-of` agent-platform→ai-gateway `part-of` agent-platform；age…｜不变｜边 Claim 归位：平台是在 runtime 外面再补注册、网关、目录；沙箱是 runtime 的组件（2026-12-25 第三轮，用户确认准则）｜校验 ae203d16
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[kubernetes-sigs/agen…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：各开源组件的定位都核到且仍在活跃发布（agent-sandbox、OpenSandbox、agentgateway、kagent、OpenFGA、Nacos、AKS Kata），"每块补哪个组件"的映射成立；变化是 OpenSandbox 仓库已迁到 opensandbox-group 并属 Agentic AI Foundation，Hosted Agent 现在能直接跑在自有 AKS 集群（预览），"自建只在三类场景下值得"需要加这一限定。"自己写 controller 语义校验与会话控制面"是作者的设计判断，无外部来源可核。｜校验 1dd67be4
