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
  - "agent registry"
  - "agent 目录"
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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-registry-c01]] agentregistry 是 agent 制品目录——六类制品按 name 加 tag 版本化，部署经运行时适配器（Kagent 等）完成；和 Nacos、Kong、AWS Agent Registry、Agent 365 的区别在于目录之外还管部署（可用 · active）
- [[agent-registry-c02]] 开源版 agentregistry 没有认证和授权，什么都放行——只能藏在网关后面（已验证 · active）
- [[agent-registry-c03]] 在 AKS 上把 agentregistry、kagent、agentgateway 接到一起有版本锁——kagent 要钉在 0.10.7、controller 端口改到 80，部署状态一直停在 Progressing，Model 只接受 bedrock（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[a2a-protocol-c04]] A2A Task 不是工作流引擎，Agent Registry 不是服务实例发现——两组最容易混的边界（可用 · active）
- [[agent-platform-c04]] 发现分三层、授权另走一条路——集群内查 CRD（RBAC 管可见性）、跨框架用 A2A Agent Card、企业级同步到 agent 目录；卡片只放对外信息、只发布 Ready 的版本（可用 · active）

**说明本页关联的 Claim**

- 本页 `part-of` [[agent-platform]]：[[agent-platform-c04]]
- 本页 `uses` [[a2a-protocol]]：[[agent-platform-c04]]
- [[ai-gateway]] `uses` 本页：[[agent-registry-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c01）
- 2026-11-29：新建。注册与发现原有的四条 Claim（发现分三层、注册中心二选一、不可变 revision、OCI 供应链）仍留在 [[agent-platform]]，本页收 agentregistry 这一实现。

## 关联概念

- [[agent-platform]] — `part-of` 完整方案七层里的注册与发现
- [[a2a-protocol]] — `uses` 跨框架发现靠 Agent Card

## 来源日记

- [[agentregistry的定位与部署实践]] — 资源模型、三条部署路径、AKS 接通与版本坑、安全边界、与其他注册中心的区别
- [[Agent基础设施系列05：完整Agent方案的三条路线]] — 七层里的注册与发现
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — CRD 即注册表、A2A Agent Card、发现与授权分开

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-registry `part-of` agent-platform｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 71b0a5d7
- 2026-12-25 13:29｜人工（/edge-claims 确认）｜新增关系 agent-registry `uses` ai-gateway；去掉关系 agent-registry `contrasts` ai-gateway｜—｜改类型 contrasts → uses，新增关系 [[agent-registry]] `uses` [[ai-gateway]]：agent-registry-c02｜校验 b495cedc
- 2026-12-25 13:39｜人工（/edge-claims 确认）｜去掉关系 agent-registry `uses` ai-gateway｜—｜退役关系 [[agent-registry]] `uses` [[ai-gateway]]：用户 2026-12-25 定方向为 ai-gateway uses agent-registry（网关路由要从注册中心取 agent 信息）｜校验 b90760d2
