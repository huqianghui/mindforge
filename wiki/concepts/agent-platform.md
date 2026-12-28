---
title: "Agent Platform"
created: "2026-11-16"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - agent
  - agent-platform
  - registry
  - governance
aliases:
  - "Agent 平台"
  - "agent platform"
  - "Agent 365"
related:
  - "[[agent-protocol-stack]]"
  - "[[foundry-agent-type-selection]]"
  - "[[agent-runtime]]"
  - "[[agent-framework]]"
  - "[[agent-harness]]"
  - "[[agent-infra-three-layers]]"
  - "[[entra-agent-id]]"
  - "[[a2a-protocol]]"
  - "[[ai-gateway]]"
  - "[[copilot-studio]]"
  - "[[foundry-agent-service]]"
  - "[[copilot-managed-runtime]]"
  - "[[reconciliation-loop]]"
---

# Agent Platform（Agent 平台）

## 摘要

Agent Platform 回答"企业怎么构建、运行、发现、治理这些 agent"。这个词有两种用法，要分开：

- **广义**：企业实际拿来用的整套产品。Copilot Studio、Foundry Agent Service、Copilot Managed Runtime 都是微软给的 agent platform，区别在替你打包了哪几层、留给你哪几层；AKS Agent Runtime 系列做的，是用 AKS 加开源组件**自己搭一个** agent platform。
- **狭义**：三层划分里最上面那一层，只管注册与目录、agent 身份、发现协议、安全合规与台账，代表是 Agent 365。它**不运行 agent**，也不在请求的数据路径上。

广义 platform 的核心是 [[agent-runtime]]：会话、模型接入、A2A、沙箱、逐请求授权这些新概念都出在那一层；Hosted Agent 本身就是一个托管的 agent runtime，Foundry 整体才是 platform。自建时，agentgateway、OpenFGA、kagent、Nacos、agent-sandbox、OpenSandbox 这些开源组件各补其中一块，语义层和胶水要自己写。agent 定义本身（一个 CRD 加 type、不可变 revision、CEL 与 controller 两级校验）是狭义 platform 与 runtime 的交界：定义由 platform 登记和发布，runtime 按定义领沙箱、跑会话。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-platform-c01]] 微软的三种托管 agent platform 打包的层数不同——Copilot Studio 三层全包、Foundry 的 Prompt Agent 全包而 Hosted Agent 只托管 runtime、Copilot Managed Runtime 托管的是应用而不是 agent；Agent 365 只做狭义 platform（待验证 · active）
- [[agent-platform-c02]] 在 AKS 上自建 agent platform，是在 agent runtime 外面再补定义注册、agent 网关与企业目录——开源组件各补一块（agent-sandbox / OpenSandbox、agentgateway、OpenFGA、kagent、Nacos、Dapr），controller 语义校验、会话控制面与"协议到会话 API"的适配要自己写（可用 · active）
- [[agent-platform-c03]] 狭义 platform 与 runtime 的治理各有一份——runtime 的治理平面在数据路径上逐请求判断，platform 在数据路径之外管台账、身份生命周期与合规；客户要的"自主可控"多半指前者（可用 · active）
- [[agent-platform-c04]] 发现分三层、授权另走一条路——集群内查 CRD（RBAC 管可见性）、跨框架用 A2A Agent Card、企业级同步到 agent 目录；卡片只放对外信息、只发布 Ready 的版本（可用 · active）
- [[agent-platform-c05]] 注册中心以谁为准二选一——Kubernetes API（CRD 即注册表，与沙箱、会话打通）或 Nacos（版本、审核、可见性、订阅，适合多集群与非 Kubernetes 系统）；选后者要自己写双向同步（可用 · active）
- [[agent-platform-c06]] agent 定义按不可变 revision 管——revision 固定的是配置（名取规范化 spec 的内容哈希、只能新建不能改），权限每次请求实时算；skills 包用 OCI artifact 按 digest 拉而不放 ConfigMap（已验证 · active）
- [[agent-platform-c07]] agent 资产的分发走 OCI 供应链——Registry 本质是内容寻址存储，skills 包、模型权重、SBOM、签名都可以作为 OCI artifact 进 ACR，按 digest 拉取、在集群侧验签（微软文档的路径是 Notation 签名加 Ratify 与 Azure Policy 验签）（可用 · active）
- [[agent-platform-c08]] 一个完整的 agent 方案要七层——Framework 或 Harness、Runtime、Gateway、注册与发现、身份、观测、安全合规；微软栈能拼齐七层，边界在 Azure 之外（可用 · active）
- [[agent-platform-c09]] 微软的 agent 治理只在流量经过微软组件时才生效——直连他云模型的流量 Agent 365 只看得到元数据；要纳入治理就让 agent 改调 AI Gateway 再转出去，代价是多绕一趟 Azure 区域（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-infra-three-layers-c01]] Hosted Agent 是托管的 Runtime、Agent 365 是 Platform 控制面——两者不在同一层，自建 runtime 与 Agent 365 不冲突（待验证 · active）

**说明本页关联的 Claim**

- [[agent-harness]] `part-of` 本页：[[agent-platform-c08]]
- 本页 `part-of` [[agent-infra-three-layers]]：[[agent-infra-three-layers-c01]]
- 本页 `uses` [[a2a-protocol]]：[[agent-platform-c04]]
- [[agent-registry]] `part-of` 本页：[[agent-platform-c04]]
- [[agent-runtime]] `contrasts` 本页：[[agent-platform-c02]]
- [[ai-gateway]] `part-of` 本页：[[agent-platform-c02]]、[[agent-platform-c09]]
- [[copilot-managed-runtime]] `implements` 本页：[[agent-platform-c01]]
- [[copilot-studio]] `implements` 本页：[[agent-platform-c01]]
- [[foundry-agent-service]] `implements` 本页：[[agent-platform-c01]]
- [[foundry-agent-type-selection]] `belongs-to` 本页：[[agent-platform-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 7 条：修订 5（c02 c03 c07 c08 c09）、确认 2（c04 c05）
- 2026-11-16：完备性补抽 [[OCI镜像工具生态]]，新增 1 条 Claim。
- 2026-11-16：独立建页。revision 一条原在 [[agent-infra-three-layers]]，原文搬来；新增托管 platform 打包层数、AKS 自建 platform、治理两处、发现三层、注册中心以谁为准五条。按用户界定区分广义（整套产品，含 runtime）与狭义（三层里的 Platform 层）两种用法：Copilot Studio、Foundry、Managed Apps 与 AKS 系列都是在讲广义的 agent platform。
- Agent 365、Nacos、kagent 作别名与证据，不建产品页（微软三支柱之外的产品沿用"产品名不建页"规则）。

## 关联概念

- [[agent-protocol-stack]] — `uses` 发现与注册依赖 A2A 卡片
- [[a2a-protocol]] — `uses` 跨框架发现靠 Agent Card；能被发现不等于能被调用
- [[reconciliation-loop]] — `uses` controller 周期复查 skills 包 digest（agent 定义的调和）
- [[agent-infra-three-layers]] — `part-of` 三层中的 Platform 层

## 来源日记

- [[Agent基础设施系列05：完整Agent方案的三条路线]] — 七层与微软栈的边界、混合与全开源方案
- [[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]] — platform 与 fleet management 的分界、三朵云、跨云四类方案、换模型演练
- [[OCI镜像工具生态]] — OCI Registry 作为 artifact 仓库：镜像、模型、SBOM、签名统一进供应链
- [[Foundry-Agent三种形态对比与选型]] — Prompt / Hosted 各托管哪几层
- [[Copilot-Studio系列03：四种Harness对比与选型]] — 选 harness 即选 runtime
- [[Copilot-Managed-Runtime系列03：宿主沙箱与安全边界]] — 托管应用平台的边界
- [[AKS-Agent-Runtime系列00：导读]] / [[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]] / [[AKS-Agent-Runtime系列10：为什么在AKS上自建]] — 在 AKS 上自建 agent platform
- [[Agent基础设施系列01：三层划分与自建路线]] — Agent 365 是 platform 控制面、自建 runtime 与它不冲突
- [[Agent基础设施系列04：Framework层与三层串联]] — Runtime ↔ Platform 接口
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — Agent CRD、revision、发现三层、注册中心选型
- [[AKS-Agent-Runtime系列09：Agent以谁的身份行事]] — agent 身份

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-platform `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 f50197d5
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-platform `part-of` agent-infra-three-layers｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 f50197d5
- 2026-12-25 13:29｜人工（/edge-claims 确认）｜去掉关系 agent-platform `contrasts` agent-harness｜—｜退役关系 [[agent-platform]] `contrasts` [[agent-harness]]：改为 agent-harness part-of agent-platform（单侧声明）｜校验 e805a753
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜去掉关系 agent-platform `contrasts` ai-gateway｜—｜退役关系 [[agent-platform]] `contrasts` [[ai-gateway]]：agent-platform-c02/c09 说网关是平台的一层，已有 ai-gateway part-of agent-platform，contrasts 类型不对（2026-12-25 第三轮）｜校验 daf13086
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜去掉关系 agent-platform `contrasts` agent-fleet-management｜—｜退役关系 [[agent-platform]] `contrasts` [[agent-fleet-management]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f5971d38
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-platform]] `contrasts` [[agent-framework]]｜—｜批准关系 [[agent-platform]] `contrasts` [[agent-framework]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f5971d38
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-platform]] `uses` [[agent-protocol-stack]]｜—｜批准关系 [[agent-platform]] `uses` [[agent-protocol-stack]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f5971d38
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-platform]] `uses` [[reconciliation-loop]]｜—｜批准关系 [[agent-platform]] `uses` [[reconciliation-loop]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f5971d38
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 agent-platform `contrasts` agent-framework｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 681ad63e
