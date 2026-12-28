---
title: "Microsoft AI Ecosystem"
created: "2026-12-23"
updated: "2026-12-23"
tags:
  - wiki
  - concept
  - azure
aliases:
  - "微软 AI 生态"
  - "Microsoft Copilot 生态"
related:
  - "[[azure-copilot-ecosystem]]"
  - "[[microsoft-ai-pillars-selection]]"
---

# Microsoft AI Ecosystem

## 摘要

微软 AI 生态的领域根节点，把分散在几个产品上的 agent 能力放在一起看。三个支柱各在一层：[[copilot-studio]] 是 Power Platform 上的 SaaS 构建产品，面向业务团队；[[foundry-agent-service]] 是 Azure 上的 PaaS agent 运行时，面向要把 AI 做进自己产品的专业开发者；[[github-copilot]] 是开发者与代码平台上的 coding agent。它们共用的底座有两块：身份治理走 [[entra-agent-id]]，Microsoft 365 侧的应用托管走 [[copilot-managed-runtime]]。[[azure-copilot-ecosystem]] 是 Azure 自带的 Copilot 一层（Copilot Agents、Azure Skills、Azure MCP Server）。

三支柱怎么选、怎么组合见 [[microsoft-ai-pillars-selection]]。各产品的事实与 Claim 记在各自节点，本页只做归口。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[azure-copilot-ecosystem-c09]] Copilot → Cowork → Super App 是人在环里位置的三次后移；微软定价已按此分档——席位价留在辅助档，Cowork 起按 Copilot Credits 计任务四项输入，但按量 ≠ 按结果；新版 Copilot 统一入口是"借 C 端 agent 形态提升企业渗透"（可用 · active）
- [[azure-copilot-ecosystem-c10]] 生态里补上了"低代码构建"与"应用托管"两层——Copilot Studio 造 agent / workflow / app，app 跑在 Copilot Managed Runtime 上；浏览器里的 app 能经 Copilot Studio Connector 同步调标准 harness 的 agent，也可以靠共享数据或"人直接用 agent"衔接（2026-12-28 复测改写，原写"调不到 agent"）（已验证 · active）
- [[azure-copilot-ecosystem-c11]] 微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台）、Copilot Studio（Power Platform 上的 SaaS 构建）、Foundry Agent Service（Azure 上的 PaaS 运行时）；三者共享 Copilot harness，身份都落在 Entra（Copilot Studio 创建 agent 时自动得到 Agent ID，Foundry agent 发布为 Agent Application 时得到专属服务主体），选型是分层组合而不是站队（可用 · active）

**说明本页关联的 Claim**

- [[copilot-managed-runtime]] `part-of` 本页：[[azure-copilot-ecosystem-c10]]
- [[copilot-studio]] `part-of` 本页：[[azure-copilot-ecosystem-c10]]、[[azure-copilot-ecosystem-c11]]
- [[foundry-agent-service]] `part-of` 本页：[[azure-copilot-ecosystem-c11]]
- [[github-copilot]] `part-of` 本页：[[azure-copilot-ecosystem-c11]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 2 条：修订 2（c09 c11）
- 2026-12-23：建页。此前这些产品都以 `part-of` 连到 [[azure-copilot-ecosystem]]，但那个节点只讲 Azure 自己的三层；按用户裁决另建本根节点，原节点归到本页之下。

## 关联概念

## 来源日记

- [[Foundry-Agent与Copilot-Studio的选型]] — 三个产品不在同一层：SaaS 构建、PaaS 运行时、coding agent

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜建页｜—｜微软 AI 生态领域根节点：用户裁决选 (a)，以新建根节点的方式落地，不改 azure-copilot-ecosystem 的范围｜校验 da39a3ee
