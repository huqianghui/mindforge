---
title: "生态里补上了\"低代码构建\"与\"应用托管\"两层——Copilot Studio 造 agent / workflow / app，app 跑在 Copilot Managed Runtime 上；浏览器里的 app 调不到 agent，两者靠共享数据或\"人直接用 agent\"衔接"
id: azure-copilot-ecosystem-c10
tags:
  - wiki
  - claim
---

### Claim: 生态里补上了"低代码构建"与"应用托管"两层——Copilot Studio 造 agent / workflow / app，app 跑在 Copilot Managed Runtime 上；浏览器里的 app 能经 Copilot Studio Connector 同步调标准 harness 的 agent，也可以靠共享数据或"人直接用 agent"衔接（2026-12-28 复测改写，原写"调不到 agent"）
- **ID**：azure-copilot-ecosystem-c10
- **关于**：[[microsoft-ai-ecosystem]]、[[copilot-studio]]、[[copilot-managed-runtime]]
- **关于关系**：[[copilot-studio]] `part-of` [[microsoft-ai-ecosystem]]；[[copilot-managed-runtime]] `part-of` [[microsoft-ai-ecosystem]]
- **来源**：[[Copilot-Studio系列01：产品全景与环境]]、[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-26｜支持｜[[Copilot-Studio系列01：产品全景与环境]]
  - 推断｜2026-10-26｜支持｜[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]
  - 推断｜2026-10-26｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
  - 推断｜2026-10-26｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
  - 本人实测｜2026-12-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜n=3 对照：一次性测试应用经 ms app dev 接宿主，ExecuteCopilotAsyncV2('mf_MindforgeAsk', body) 带占位 notificationUrl 两次都同步返回 agent 按指令的回答（17.2 s / 5.8 s，completed 均为 false），不带 notificationUrl 的对照返回 400 Invalid request body——10-27 的"走不通"是漏填这一参数
  - 官方文档｜2026-12-28｜支持｜[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)｜原句：This action returns agent responses synchronously；notificationUrl：Placeholder URL ... The API requires this URL but doesn't use it in synchronous mode；前提是已发布的 agent
- **复核**：2026-12-28 修订——依据：[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]（2026-12-28 对照复测）、[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)

> 两层的细节分别归口 [[copilot-studio]] 与 [[copilot-managed-runtime]]，harness 选型归口 [[copilot-studio-harness-selection]]。与本页既有的 Azure Copilot Agents / Skills / MCP 不同，这两层的地基是 Power Platform（环境、Dataverse、Connector、DLP），治理横跨 M365 与 Power Platform 两个 admin center；与 Foundry Agent Service 不在同一层（SaaS 构建产品 vs Azure agent 运行时）。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4fae9926
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于 azure-copilot-ecosystem、copilot-studio、…→azure-copilot-ecosystem、copilot-studio、…；关于关系 copilot-studio `part-of` azure-copilot-…→copilot-studio `part-of` microsoft-ai-e…｜不变｜关系类型按用户裁决改写：copilot-studio part-of azure-copilot-ecosystem、copilot-managed-runtime part-of azure-copilot-ecosystem｜校验 46815c84
- 2026-12-23 19:16｜人工（用户裁决，Claude Code 执行）｜关于 azure-copilot-ecosystem、copilot-studio、…→microsoft-ai-ecosystem、copilot-studio、c…｜不变｜主节点改为 microsoft-ai-ecosystem：这条讲的是整个微软 AI 生态，azure-copilot-ecosystem 收回只讲 Azure 自带的一层（用户裁决）｜校验 7f088fd2
- 2026-12-28 14:25｜/revalidate｜论断 生态里补上了"低代码构建"与"应用托管"两层——Copilot Studio …→生态里补上了"低代码构建"与"应用托管"两层——Copilot Studio …；最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：Copilot-Managed-Runti…；新增证据 本人实测/支持、官方文档/支持｜等级 待验证→已验证；置信度 0.5→0.9；状态 stale→active｜修订："浏览器里的 app 调不到 agent"已被对照复测推翻，改为能经 Copilot Studio Connector 同步调标准 harness 的 agent｜校验 c45ee6be
- 2026-12-28 14:37｜人工（用户确认，Claude Code 执行）｜复核 2026-12-28 修订——依据：Copilot-Managed-Runti…→2026-12-28 修订——依据：Copilot-Managed-Runti…｜不变｜来源文章改名：系列 10 标题按 2026-12-28 复测改为《调用 Copilot Studio Agent 的误判与跑通》；证据项出处保留旧名（文章 frontmatter 加 aliases 解析）｜校验 905d18c7
