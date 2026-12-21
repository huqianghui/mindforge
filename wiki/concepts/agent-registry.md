---
title: "Agent Registry"
created: "2026-11-29"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - agent-platform
  - agent-registry
  - agentregistry
  - mcp-registry
aliases:
  - "Agent 注册与发现"
  - "agent 注册中心"
  - "agentregistry"
related:
  - "[[agent-platform]]"
  - "[[ai-gateway]]"
  - "[[a2a-protocol]]"
---

# Agent Registry（Agent 注册与发现）

## 摘要

注册与发现是完整 agent 方案七层里的一层：回答"有哪些 agent、哪些工具和技能、各自什么版本、在哪能调到"。它和网关分工明确——注册中心解决"找得到"，网关解决"调得通、管得住"；能被发现不等于能被调用，授权另走一条路。

实现上有几种取向：Kubernetes API 本身当注册表（CRD 与沙箱、会话打通）、Nacos 这类通用注册中心、云厂商的 agent 目录（AWS Agent Registry、Agent 365），以及 Solo.io 开源的 agentregistry——它把 MCP server、agent、skill、prompt、plugin、model 当作制品管理，目录之外还管部署。

## Claims

### Claim: agentregistry 是 agent 制品目录——六类制品按 name 加 tag 版本化，并能部署到本地或 Kubernetes 运行时；和 Nacos、Kong、AWS Agent Registry、Agent 365 的区别在于目录之外还管部署
- **ID**：agent-registry-c01
- **来源**：[[agentregistry的定位与部署实践]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 六类：MCP server、agent、skill、prompt、plugin、model。部署路径不对称：v0.4.0 里只有本地运行时会自动配置 agentgateway 路由，Kubernetes 运行时只生成 kagent 资源，网关路由要自己写。

### Claim: 开源版 agentregistry 没有认证和授权，什么都放行——只能藏在网关后面
- **ID**：agent-registry-c02
- **来源**：[[agentregistry的定位与部署实践]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 因此它在 AKS 上的定位是网关后面的内部目录，对外的访问控制交给 agentgateway，与 [[ai-gateway]] 里"注册中心不在数据路径"的判断一致。

### Claim: 在 AKS 上把 agentregistry、kagent、agentgateway 接到一起有版本锁——kagent 要钉在 0.10.7、controller 端口改到 80，部署状态一直停在 Progressing，Model 只接受 bedrock
- **ID**：agent-registry-c03
- **来源**：[[agentregistry的定位与部署实践]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 这是 v0.4.0 时的实测状态，kagent 1.x 的 CRD 与之不兼容；属于会随版本变化的事实，复核时以新版本为准。

## 冲突与演进

- 2026-11-29：新建。注册与发现原有的四条 Claim（发现分三层、注册中心二选一、不可变 revision、OCI 供应链）仍留在 [[agent-platform]]，本页收 agentregistry 这一实现。

## 关联概念

- [[agent-platform]] — `part-of` 完整方案七层里的注册与发现
- [[ai-gateway]] — `contrasts` 注册中心解决找得到，网关解决调得通、管得住
- [[a2a-protocol]] — `uses` 跨框架发现靠 Agent Card

## 来源日记

- [[agentregistry的定位与部署实践]] — 资源模型、三条部署路径、AKS 接通与版本坑、安全边界、与其他注册中心的区别
- [[Agent基础设施系列05：完整Agent方案的三条路线]] — 七层里的注册与发现
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — CRD 即注册表、A2A Agent Card、发现与授权分开
