---
title: "微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台）、Copilot Studio（Power Platform 上的 SaaS 构建）、Foundry Agent Service（Azure 上的 PaaS 运行时）；三者共享 Copilot harness，身份都落在 Entra（Copilot Studio 创建 agent 时自动得到 Agent ID，Foundry agent 发布为 Agent Application 时得到专属服务主体），选型是分层组合而不是站队"
id: azure-copilot-ecosystem-c11
tags:
  - wiki
  - claim
---

### Claim: 微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台）、Copilot Studio（Power Platform 上的 SaaS 构建）、Foundry Agent Service（Azure 上的 PaaS 运行时）；三者共享 Copilot harness，身份都落在 Entra（Copilot Studio 创建 agent 时自动得到 Agent ID，Foundry agent 发布为 Agent Application 时得到专属服务主体），选型是分层组合而不是站队
- **ID**：azure-copilot-ecosystem-c11
- **关于**：[[microsoft-ai-ecosystem]]、[[github-copilot]]、[[copilot-studio]]、[[foundry-agent-service]]
- **关于关系**：[[foundry-agent-service]] `uses` [[github-copilot]]；[[github-copilot]] `part-of` [[microsoft-ai-ecosystem]]；[[copilot-studio]] `part-of` [[microsoft-ai-ecosystem]]；[[foundry-agent-service]] `part-of` [[microsoft-ai-ecosystem]]；[[copilot-studio]] `contrasts` [[github-copilot]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[GitHub-Copilot系列01：产品全景与竞争格局]]、[[Copilot-Studio系列03：四种Harness对比与选型]]
- **首次出现**：2026-11-07
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-07｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-11-07｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]
  - 推断｜2026-11-07｜支持｜[[Copilot-Studio系列03：四种Harness对比与选型]]
  - 官方文档｜2026-12-28｜支持｜[The GitHub Copilot harness is now the Microsoft Copilot harness](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/the-github-copilot-harness-in-copilot-studio-is-now-the-microsoft-copilot-harness)｜同一套 harness 在多个 Copilot 体验间共享，Copilot Studio 一侧改名 Microsoft Copilot harness
  - 官方文档｜2026-12-28｜支持｜[Use the Microsoft Copilot harness with prompt agents](https://learn.microsoft.com/en-za/azure/foundry/agents/how-to/use-tools-skills-copilot-harness?pivots=portal)｜Foundry 提示 agent 创建时可选该 harness，定义里是 microsoft_copilot_preview，仍为公开预览
  - 官方文档｜2026-12-28｜支持｜[GitHub Copilot SDK is becoming Microsoft Copilot SDK](https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk)｜SDK 是 Microsoft Copilot harness 的编程接口，跨微软与 GitHub 产品共享
  - 官方文档｜2026-12-28｜限定｜[Explore governance and identity for agents](https://learn.microsoft.com/en-in/training/modules/build-solutions-microsoft-agent-platform/6-explore-governance-identity)｜Copilot Studio agent 创建即得 Entra Agent ID；Foundry agent 发布为 Agent Application 时得专属服务主体；Agent 365 统一登记治理，Foundry 与第三方 agent 需显式注册
- **复核**：2026-12-28 修订——依据：[The GitHub Copilot harness is now the Microsoft Copilot harness](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/the-github-copilot-harness-in-copilot-studio-is-now-the-microsoft-copilot-harness)、[Use the Microsoft Copilot harness with prompt agents](https://learn.microsoft.com/en-za/azure/foundry/agents/how-to/use-tools-skills-copilot-harness?pivots=portal)、[GitHub Copilot SDK is becoming Microsoft Copilot SDK](https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk)

> **原论断**：微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台）、Copilot Studio（Power Platform 上的 SaaS 构建）、Foundry Agent Service（Azure 上的 PaaS 运行时）；三者共享 Copilot harness 与 Entra Agent ID，选型是分层组合而不是站队
>
> **修订说明（2026-12-28 修订）**：原标题写三支柱"共享 Copilot harness 与 Entra Agent ID"。共享 harness 成立；但只核到 Copilot Studio 创建 agent 时自动获得 Entra Agent ID，Foundry agent 是发布为 Agent Application 时得到专属服务主体，GitHub Copilot 一侧没有查到。改为"身份都落在 Entra"，各自的获得方式分开写。
>
> 以下为原记录：
>
> 三者的构建者、计费和治理各不相同：[[github-copilot]] 面向开发者，入口是 IDE / CLI / app / github.com，底座是 GitHub Enterprise 的策略与度量，按席位加 AI credits；[[copilot-studio]] 面向业务制作者与 fusion team，地基是 Power Platform 环境、Dataverse、Connector、DLP，按 Copilot Credits；[[foundry-agent-service]] 面向专业开发者，地基是 Azure 订阅、RBAC、私网，按量计费。把它们连起来的有两样：同一套 Copilot harness（GitHub Copilot 的 agent loop、Copilot Studio 的 Microsoft Copilot harness（原 GitHub Copilot harness）、Foundry 的 `microsoft_copilot_preview` 托管 harness），以及治理面的 Entra 身份与 Agent 365（Copilot Studio agent 创建即自动获得 Entra Agent ID，Foundry agent 发布为 Agent Application 时获得专属服务主体，Foundry 与第三方 agent 需显式登记到 Agent 365）。大企业里三者常同时存在、分属不同团队，选型的重点是接缝处走哪条官方支持的路。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5d97bae2
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 github-copilot `part-of` azure-copilot-…→github-copilot `part-of` azure-copilot-…｜不变｜补「关于关系」：这条 Claim 说明了 foundry-agent-service uses github-copilot｜校验 0fd47daa
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于 azure-copilot-ecosystem、github-copilot、…→azure-copilot-ecosystem、github-copilot、…；关于关系 github-copilot `part-of` azure-copilot-…→foundry-agent-service `uses` github-cop…｜不变｜关系类型按用户裁决改写：github-copilot part-of azure-copilot-ecosystem、copilot-studio part-of azure-copilot-ecosystem、foundry-agent-service part-of azure-copilot-ecosystem｜校验 5419f762
- 2026-12-23 19:16｜人工（用户裁决，Claude Code 执行）｜关于 azure-copilot-ecosystem、github-copilot、…→microsoft-ai-ecosystem、github-copilot、c…｜不变｜主节点改为 microsoft-ai-ecosystem：这条讲的是整个微软 AI 生态，azure-copilot-ecosystem 收回只讲 Azure 自带的一层（用户裁决）｜校验 91a1d506
- 2026-12-25 14:23｜/edge-claims｜关于关系 foundry-agent-service `uses` github-cop…→foundry-agent-service `uses` github-cop…｜不变｜边 Claim 归位：三支柱定位不同（2026-12-25 第三轮，用户确认准则）｜校验 72c17996
- 2026-12-28 15:50｜/revalidate｜论断 微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台…→微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台…；最近更新 2026-11-07→2026-12-28；复核 （无）→2026-12-28 修订——依据：[The GitHub Copilot h…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：共享同一套 harness 与 Foundry 的 microsoft_copilot_preview、Copilot Studio 的改名都核到；Entra Agent ID 只核到 Copilot Studio 创建时自动生成，Foundry 是发布为 Agent Application 时得到专属服务主体，GitHub Copilot 一侧未核到，需要把"共享 Entra Agent ID"改成更准确的说法。｜校验 875250b5
