---
title: "Foundry Agent Service"
created: "2026-11-07"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - azure
  - foundry
  - agent
aliases:
  - "Foundry Agent Service（Azure 上的 agent 运行时）"
  - "Azure AI Agent Service"
  - "Azure AI Foundry Agent"
  - "Foundry Agent"
related:
  - "[[agent-platform]]"
  - "[[agent-runtime]]"
  - "[[azure-copilot-ecosystem]]"
  - "[[foundry-agent-type-selection]]"
  - "[[copilot-studio]]"
  - "[[github-copilot]]"
  - "[[entra-agent-id]]"
  - "[[agent-sandbox]]"
  - "[[agent-harness]]"
  - "[[skill-pattern]]"
---

# Foundry Agent Service（Azure 上的 agent 运行时）

## 摘要

Foundry Agent Service（前身 Azure AI Agent Service）是 Azure 上的 **PaaS agent 运行时**，面向要把 AI 做进自己产品的专业开发者：用 SDK / REST / 容器构建，按 Azure 订阅按量计费，治理走 Azure RBAC、私网和 Entra agent identity。它和 [[copilot-studio]]（Power Platform 上的 SaaS 构建产品）、[[github-copilot]]（开发者与代码平台上的 coding agent）是微软 AI 技术栈的三个支柱。

官方 agent 类型现在只有两类：**Prompt Agent**——Foundry 替你运行，你只声明 instructions、tools、model、knowledge；**Hosted Agent**——你用任意框架写代码打包成容器，Foundry 替你托管。原来的 Workflow Agent 已不再是官方类型、定于 2026-12-01 退役，多 agent 编排下沉到 Agent Framework 代码、harness 原语和 A2A。两类怎么选见决策页 [[foundry-agent-type-selection]]，身份模型见 [[entra-agent-id]]；本页收产品定位、运行模型、演进与接缝。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[foundry-agent-service-c01]] Foundry 的产品差异在"运行时归谁"——Prompt Agent 是 Foundry 帮你运行，Hosted Agent 是你运行、Foundry 托管；Workflow Agent 已移出官方类型（定于 2026-12-01 退役）（可用 · active）
- [[foundry-agent-service-c02]] Hosted Agent 的运行模型是"每 session 一个 VM 级沙箱 + 三种调用协议"——Responses 是厚封装（平台托管对话历史），Invocations 是薄封装（直接交出沙箱句柄）（可用 · active）
- [[foundry-agent-service-c03]] 2026 年 Foundry 的路线是"先把运行时做完、编排下沉到代码、再开放托管 harness"——Copilot harness 进入 Foundry 后多了"Microsoft 跑 loop、你只声明"的第三种做法（可用 · active）
- [[foundry-agent-service-c04]] Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 对 Prompt 与 Hosted 两类 agent 接法不同，Copilot Studio 调 Foundry agent 要经 connected agent 且须开 Activity 协议，治理在 Entra Agent ID 与 Agent 365 汇合（可用 · active）
- [[foundry-agent-service-c05]] Foundry 的 skill 是文本而不是可执行代码，能不能用 skill、怎么装进上下文取决于 harness 归谁——换上 Copilot harness 的 Prompt Agent 才能直接挂 skill（可用 · active）
- [[foundry-agent-service-c06]] Hosted Agents 已包了自建 agent runtime 里最费劲的几块——每会话 VM 沙箱、空闲释放与带状态恢复、会话与对话分开、部署即建 agent identity、按用户隔离会话（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-platform-c01]] 微软的三种托管 agent platform 打包的层数不同——Copilot Studio 三层全包、Foundry 的 Prompt Agent 全包而 Hosted Agent 只托管 runtime、Copilot Managed Runtime 托管的是应用而不是 agent；Agent 365 只做狭义 platform（待验证 · active）
- [[azure-copilot-ecosystem-c08]] Foundry Agents 侧 Skill 加载三路径均未文档化打通——toolbox 不可变版本 + 显式 publish 是治理特征（可用 · outdated）
- [[azure-copilot-ecosystem-c11]] 微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台）、Copilot Studio（Power Platform 上的 SaaS 构建）、Foundry Agent Service（Azure 上的 PaaS 运行时）；三者共享 Copilot harness，身份都落在 Entra（Copilot Studio 创建 agent 时自动得到 Agent ID，Foundry agent 发布为 Agent Application 时得到专属服务主体），选型是分层组合而不是站队（可用 · active）

**说明本页关联的 Claim**

- [[copilot-studio]] `contrasts` 本页：[[foundry-agent-service-c04]]
- 本页 `constrains` [[foundry-agent-type-selection]]：[[foundry-agent-service-c01]]
- 本页 `implements` [[agent-platform]]：[[agent-platform-c01]]
- 本页 `implements` [[agent-runtime]]：[[foundry-agent-service-c06]]
- 本页 `part-of` [[microsoft-ai-ecosystem]]：[[azure-copilot-ecosystem-c11]]
- 本页 `uses` [[agent-harness]]：[[foundry-agent-service-c03]]
- 本页 `uses` [[entra-agent-id]]：[[foundry-agent-service-c06]]
- 本页 `uses` [[github-copilot]]：[[azure-copilot-ecosystem-c11]]
- 本页 `uses` [[skill-pattern]]：[[foundry-agent-service-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 4 条：修订 4（c01 c02 c03 c04）
- 2026-07-21：Foundry 系列首次提取时只建了决策页 [[foundry-agent-type-selection]]，产品本身未建概念页，论断分散在决策页、[[azure-copilot-ecosystem]]、[[entra-agent-id]]、[[voice-live-agent]]。
- 2026-11-07：用户裁决——GitHub Copilot、Copilot Studio、Foundry Agent Service 是微软 AI 技术栈的三个支柱，学微软技术栈绕不过去，即使是产品名、概念简单也各自单独建页。按此补建本页；选型类论断仍留在决策页，不重复。

## 关联概念

- [[agent-platform]] — `implements` Foundry 整体是托管 agent platform
- [[agent-runtime]] — `implements` Hosted Agent 本身是托管的 agent runtime
- [[microsoft-ai-ecosystem]] — `part-of` 微软 AI 生态里的 PaaS agent 运行时这一支
- [[github-copilot]] — `uses` Foundry 托管 harness（`microsoft_copilot_preview`）用的就是 GitHub Copilot 的那套 Copilot harness
- [[entra-agent-id]] — `uses` 每个 agent 签发 Entra agent identity，Prompt 与 Hosted 身份层同源
- [[agent-sandbox]] — `uses` Hosted Agent 每 session 一个 VM 级隔离沙箱，scale-to-zero + 有状态恢复
- [[foundry-agent-type-selection]] — `constrains` 建 agent 前先在 Prompt / Hosted 之间做运行时归属的选型
- [[agent-harness]] — `uses` 托管 harness 进入 Foundry：Microsoft 跑 loop、开发者只声明
- [[skill-pattern]] — `uses` skill 是文本，能不能挂、怎么进上下文取决于 harness 归谁

## 来源日记

- [[Foundry-Agent三种形态对比与选型]] — 两类 agent 的定位、运行时、十维对比、治理分层、Voice Live 组合、80/20 选型
- [[Foundry-Toolbox与Skills解析]] — Skills API、两种交付模式、Toolbox 版本发布、执行环境与成本模型
- [[Entra-Agent-ID的双层身份模型]] — Blueprint 与 agent identity 双层身份、Foundry 实操
- [[Foundry-Agent与Copilot-Studio的选型]] — 与 Copilot Studio、Voice Live 的分层关系、2026 Roadmap、硬约束与决策树
- [[GitHub-Copilot系列01：产品全景与竞争格局]] — Microsoft Copilot harness in Foundry（公开预览）
- [[AKS-Agent-Runtime系列10：为什么在AKS上自建]] — Hosted Agents 与 AKS 自建九篇逐项对照（2026-11-13）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 foundry-agent-service `part-of` microsoft-ai-ecosystem；去掉关系 foundry-agent-service `part-of` azure-copilot-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c38d0f68
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[foundry-agent-service]] `uses` [[agent-sandbox]]｜—｜批准关系 [[foundry-agent-service]] `uses` [[agent-sandbox]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c38d0f68
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 foundry-agent-service `contrasts` copilot-studio｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 4e21b6ec
