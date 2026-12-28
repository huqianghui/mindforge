---
title: "GitHub Copilot"
created: "2026-11-07"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - github-copilot
  - coding-agent
  - agent-harness
aliases:
  - "GitHub Copilot（GitHub 的 coding agent 平台）"
  - "Copilot CLI"
  - "Copilot app"
  - "Copilot harness"
related:
  - "[[azure-copilot-ecosystem]]"
  - "[[agent-memory-lifecycle]]"
  - "[[copilot-studio]]"
  - "[[harness-engineering]]"
  - "[[model-routing]]"
  - "[[agent-sandbox]]"
  - "[[agent-harness]]"
---

# GitHub Copilot（GitHub 的 coding agent 平台）

## 摘要

GitHub Copilot 已经从 IDE 补全插件变成一套平台：入口有 IDE、CLI、桌面 Copilot app、github.com 与 Mobile、Slack 与 Teams，共享同一份 session；中间是统一的 Copilot harness、Fusion 多模型编排和 GitHub Intelligence（Memory、Dreaming、代码搜索）；执行位置分本地沙箱、远程 Agent Host、云沙箱和 Actions；底座是 GitHub Enterprise 的代码平台、策略和度量。同一个 harness 也以 Microsoft Copilot SDK 和 Foundry 托管 harness 的形式开放，成为微软跨产品共用的 agent 底座。

本库对它的理解来自三篇：产品全景与竞争格局、Memory 与 Dreaming 的机制（放进 RSI 框架看）、以及实际去开 Dreaming 时理清的企业 / 组织 / 个人 / 仓库四层设置。记忆机制本身的通用论断归在 [[agent-memory-lifecycle]]，本页收产品结构、选型与治理。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[github-copilot-c01]] GitHub Copilot 已是四层系统而非编辑器插件——入口、harness、执行位置、治理；竞争上 Codex / Claude Code 强在 agent 本身，Copilot 强在 agent 之外的代码平台（可用 · active）
- [[github-copilot-c02]] Fusion 让用户选 effort 而不是选模型——内部按任务走 Single / Cascade / Critique，代价是同一提示两次可能走不同的模型组合，调试变难（可用 · active）
- [[github-copilot-c03]] 二次开发分三层——定制 Copilot、用 SDK 嵌进自己的程序、用托管 harness 做与编码无关的业务 agent；同一个 harness 成了可复用的产品（可用 · active）
- [[github-copilot-c04]] 团队级自动化有两条路——Automations 是产品内配置的功能，Agentic Workflows 是进仓库、走 PR、编译成 Actions YAML 的代码（可用 · active）
- [[github-copilot-c05]] 企业推广先查治理默认值和度量盲区——未配置的 GA 功能默认继承开启；usage metrics 依赖客户端遥测，impact dashboard 的合并率差异只是相关性（可用 · active）
- [[github-copilot-c06]] Copilot 功能开关是企业、组织、个人账号、个人仓库四层叠加的生效值——"Let organizations decide"只说明组织有选择权，排查要从个人页面的生效值往上反推（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[azure-copilot-ecosystem-c11]] 微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台）、Copilot Studio（Power Platform 上的 SaaS 构建）、Foundry Agent Service（Azure 上的 PaaS 运行时）；三者共享 Copilot harness，身份都落在 Entra（Copilot Studio 创建 agent 时自动得到 Agent ID，Foundry agent 发布为 Agent Application 时得到专属服务主体），选型是分层组合而不是站队（可用 · active）
- [[microsoft-ai-pillars-selection-c06]] GitHub Copilot 在客户方案里的位置是开发者侧与代码平台——选型先问代码托管在哪、身份与设备用什么（可用 · active）

**说明本页关联的 Claim**

- [[copilot-studio]] `contrasts` 本页：[[azure-copilot-ecosystem-c11]]
- [[foundry-agent-service]] `uses` 本页：[[azure-copilot-ecosystem-c11]]
- 本页 `part-of` [[microsoft-ai-ecosystem]]：[[azure-copilot-ecosystem-c11]]
- 本页 `uses` [[agent-harness]]：[[github-copilot-c01]]、[[github-copilot-c03]]
- [[microsoft-ai-pillars-selection]] `uses` 本页：[[microsoft-ai-pillars-selection-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c01）
- 2026-11-04：系列 01、02 首次提取时按"产品名不单独建页"先例未建页，论断分散注入 [[azure-copilot-ecosystem]]、[[agent-memory-lifecycle]]、[[harness-engineering]]、[[model-routing]]、[[recursive-self-improvement]] 等页。
- 2026-11-07：用户指出图谱中缺 GitHub Copilot 节点，与 [[copilot-studio]]（8 篇系列建产品页）口径不一致；系列已到 3 篇，按同一口径建页。两条 Claim 从 [[azure-copilot-ecosystem]] 迁入，系列 01 补 4 条；记忆机制的通用论断仍留在 [[agent-memory-lifecycle]]，不重复。

## 关联概念

- [[microsoft-ai-ecosystem]] — `part-of` 微软 AI 生态里面向开发者与代码平台的那一支
- [[agent-memory-lifecycle]] — `implements` Copilot Memory 与 Dreaming 是该页记忆生命周期机制的产品实现（候选）
- [[harness-engineering]] — `implements` VS Code、CLI、app 统一到同一个 harness，harness 决定 agent 表现
- [[model-routing]] — `implements` Fusion 按 effort 档在多模型间路由（Single / Cascade / Critique）
- [[agent-sandbox]] — `uses` 云沙箱（托管隔离 micro-VM、关闭存快照）是 session 的默认执行环境
- [[agent-harness]] — `uses` 入口、harness、执行位置、治理四层里的一层

## 来源日记

- [[2026-11-03-周二]] — GitHub Copilot 系列 01、02 成文
- [[2026-11-06-周五]] — GitHub Copilot 系列 03 成文
- [[GitHub-Copilot系列01：产品全景与竞争格局]] — 五个入口、harness 与 Fusion、二次开发三层、治理与度量、竞争格局
- [[GitHub-Copilot系列02：Memory、Dreaming与自我改进]] — Memory 与 Dreaming 的机制、放进 RSI 框架看
- [[GitHub-Copilot系列03：Memory与Dreaming的分层配置]] — 企业 / 组织 / 个人 / 仓库四层设置、多组织取最严格、Disabled 反推排查

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 github-copilot `part-of` microsoft-ai-ecosystem；去掉关系 github-copilot `part-of` azure-copilot-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 22125e8b
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 github-copilot `implements` agent-memory-lifecycle｜—｜改为候选 [[github-copilot]] `implements` [[agent-memory-lifecycle]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 7699c4df
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[github-copilot]] `implements` [[harness-engineering]]｜—｜批准关系 [[github-copilot]] `implements` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 7699c4df
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[github-copilot]] `implements` [[model-routing]]｜—｜批准关系 [[github-copilot]] `implements` [[model-routing]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 7699c4df
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[github-copilot]] `uses` [[agent-sandbox]]｜—｜批准关系 [[github-copilot]] `uses` [[agent-sandbox]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 7699c4df
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 github-copilot `contrasts` copilot-studio｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 8d72092a
