---
title: "Azure Copilot Ecosystem"
created: "2026-04-11"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - azure
  - copilot
  - mcp
aliases:
  - "Azure Copilot"
  - "Azure Skills"
  - "Azure MCP Server"
related:
  - "[[mcp-vs-cli]]"
  - "[[skill-hub-ecosystem]]"
---

# Azure Copilot Ecosystem

## 摘要

Azure Copilot 生态包含三个层次：Azure Copilot Agents（Portal 内的 agent，Troubleshooting、Observability 已 GA，其余仍在 preview）、Azure Skills（Azure Skills Plugin 打包的 26+ 个工作流 skill）、Azure MCP Server（40+ 个 Azure 服务、按命名空间合并后的 59 个工具）。Copilot Agents 的对话交互只在 Portal，通用调用 API / SDK 未见文档（只有 Observability Agent 能以 ARM / Bicep 资源方式部署），因此编程化的 Agentic Infrastructure 路径仍是组合使用 Skills + MCP Server + CLI。（2026-11-07 /revalidate 后同步更新）

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[azure-copilot-ecosystem-c01]] Azure Copilot Agents 的对话交互只在 Portal，通用调用 API/SDK 未见文档——Observability Agent 可经 ARM / Bicep 部署是例外（可用 · active）
- [[azure-copilot-ecosystem-c02]] Azure 编程化 Agentic 路径 = Azure Skills + Azure MCP Server + CLI（可用 · active）
- [[azure-copilot-ecosystem-c03]] Azure MCP Server 按服务命名空间组织工具——默认每个服务一个工具，工具总数随模式和版本变化，以 azmcp tools list 为准（可用 · active）
- [[azure-copilot-ecosystem-c04]] AI Shell (aish) 已归档，az copilot 命令不存在（可用 · active）
- [[azure-copilot-ecosystem-c05]] Azure Skills 三层架构——"脑"（Skills）+"眼"（MCP）+"手"（CLI）（可用 · active）
- [[azure-copilot-ecosystem-c06]] Azure Skills 预编排工具路由而非让 Agent 自行选择（可用 · active）
- [[azure-copilot-ecosystem-c07]] AG-UI 是 Foundry "custom protocols" 之一——Microsoft Agent Framework 已宣布支持（可用 · active）
- [[azure-copilot-ecosystem-c08]] Foundry Agents 侧 Skill 加载三路径均未文档化打通——toolbox 不可变版本 + 显式 publish 是治理特征（可用 · outdated）
- [[azure-copilot-ecosystem-c09]] Copilot → Cowork → Super App 是人在环里位置的三次后移；微软定价已按此分档——席位价留在辅助档，Cowork 起按 Copilot Credits 计任务四项输入，但按量 ≠ 按结果；新版 Copilot 统一入口是"借 C 端 agent 形态提升企业渗透"（待验证 · stale）
- [[azure-copilot-ecosystem-c10]] 生态里补上了"低代码构建"与"应用托管"两层——Copilot Studio 造 agent / workflow / app，app 跑在 Copilot Managed Runtime 上；浏览器里的 app 调不到 agent，两者靠共享数据或"人直接用 agent"衔接（待验证 · stale）
- [[azure-copilot-ecosystem-c11]] 微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台）、Copilot Studio（Power Platform 上的 SaaS 构建）、Foundry Agent Service（Azure 上的 PaaS 运行时）；三者共享 Copilot harness 与 Entra Agent ID，选型是分层组合而不是站队（待验证 · stale）

**说明本页关联的 Claim**

- [[ag-ui-protocol]] `part-of` 本页：[[azure-copilot-ecosystem-c07]]
- [[cost-per-task]] `grounds` 本页：[[azure-copilot-ecosystem-c09]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-04：从 AG-UI 篇与 Foundry Toolbox/Skills 篇补充协议面（AG-UI 向上补齐）与 skill 治理面（toolbox 版本化、三路径不通、harness 实现权）两条新证据。
- 2026-09-28：注入 FinOps 系列 01 Claim——从 Skills/协议/治理面扩展到产品阶段与定价面（Copilot/Cowork/Super App 三档、Copilot Credits 计价、C 端引 B 端分发策略）；页面自 08-04 起首次更新。
- 2026-11-07：注入 GitHub Copilot 系列 03 Claim——从产品形态扩展到治理面的策略叠加规则（四层设置、最严格取值、生效值反推排查）。
- 2026-11-07：GitHub Copilot 两条 Claim（四层系统与竞争格局、四层策略叠加）迁至新建的 [[github-copilot]]，本页保留微软 Azure / M365 一侧的生态与定价论断。
- 2026-11-07：用户裁决三个支柱各自建页（[[github-copilot]]、[[copilot-studio]]、[[foundry-agent-service]]），本页作为总页补"三支柱"Claim，三页各以 part-of 挂回本页。

- 2026-11-07：/revalidate 复核——确认 3（其中 1 条 +0.1）、修订 4、退役 1

## 关联概念

- [[mcp-vs-cli]] — `implements` Azure Skills 是 MCP 与 CLI 共存互补的最佳实战案例
- [[skill-hub-ecosystem]] — `contrasts` Azure Skills 是 Microsoft 官方的 Skill 实现，与社区 Skill Hub 构成互补
- [[microsoft-ai-ecosystem]] — `part-of` 微软 AI 生态里 Azure 自带的 Copilot 一层：Copilot Agents、Azure Skills、Azure MCP Server

## 来源日记

- [[2026-04-11-周六]] — agenticInfraOps 任务中发现 Azure Copilot 限制并整理编程化路径
- [[2026-04-12-周日]] — 追踪任务延续
- [[2026-04-13-周一]] — 追踪任务延续；Microsoft Skills 学习任务
- [[2026-05-14-周四]] — 深入学习 Azure Skills 三层架构和工具路由机制
- [[AG-UI协议解析]] — AG-UI 属 Foundry custom protocols、MAF 已支持（2026-07-30）
- [[Foundry-Toolbox与Skills解析]] — toolbox 治理、skill 三路径不通、Copilot Studio 三 harness（2026-07-30）
- [[FinOps系列01：从token价格到任务花费]] — 三阶段 = 人在环位置三次后移、微软定价分档表、按量≠按结果、C 端思路引到 B 端、三类使用洞见能给什么（2026-09-26）
- [[2026-10-29-周四]] — Copilot Studio 系列 01–08、Copilot Managed Runtime 系列 01–13 归口为两个新概念页
- [[2026-11-03-周二]] — GitHub Copilot 系列 01 成文：借 Universe 2026 梳理产品生态与竞争
- [[GitHub-Copilot系列01：产品全景与竞争格局]] — 四层全景、五个入口、二次开发三层、治理与度量、竞争格局
- [[2026-11-06-周五]] — GitHub Copilot 系列 03 成文
- [[GitHub-Copilot系列03：Memory与Dreaming的分层配置]] — Memory 与 Dreaming 的四层设置、多组织取最严格、Disabled 反推排查顺序

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 azure-copilot-ecosystem `part-of` microsoft-ai-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 aed9b623
