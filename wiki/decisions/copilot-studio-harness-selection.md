---
title: "Copilot Studio Harness Selection"
created: "2026-10-29"
updated: "2026-11-24"
tags:
  - wiki
  - decision
  - copilot-studio
  - agent
  - harness
aliases:
  - "Copilot Studio harness 选型（Standard / Microsoft Copilot / Customer Conversation）"
  - "Microsoft Copilot harness"
  - "GitHub Copilot harness"
decision_status: "active"
related_concepts:
  - "[[copilot-studio]]"
  - "[[copilot-managed-runtime]]"
  - "[[harness-engineering]]"
  - "[[foundry-agent-type-selection]]"
related_methods: []
related:
  - "[[agent-harness]]"
  - "[[agent-platform]]"
---

# Copilot Studio Harness Selection（Copilot Studio harness 选型）

## 背景

Copilot Studio 里建 agent 时要先选 harness——夹在"你配置的 agent"与模型之间的运行时，决定什么时候调模型、塞哪些上下文、调哪个工具、怎么计费。官方 [Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview) 现列三种：**Microsoft Copilot harness**（推理密集、多步、跨工具，原生读写 Word / Excel / PowerPoint / PDF，每个任务跑在 Copilot Studio 管控的沙箱里，按 Copilot Credits 计费）、**Customer Conversation harness**（面向客户的语音与聊天，多 agent 架构，各子 agent 有自己的转人工路径，按 Credits 计费）、**Standard harness**（按你定义的 topics、prompts 与路径走，规则明确、要稳定可预测）。

口径变化：2026-10 本库实测时官方与门户列的是四种——Standard、GitHub Copilot、Copilot Chat、Customer Conversation（预览）。Microsoft Copilot harness 的职责对应当时的 GitHub Copilot harness；Copilot Chat（往 M365 Copilot 编排器里挂指令与知识的声明式 agent）不再作为单独的 harness 列出，官方页面没有说明是改名还是合并。下文涉及"四种"的实测结论保留并注明时间；执行分布当时观察到的是三套服务：Standard → 经典运行时（前身 Power Virtual Agents），GitHub Copilot → Agentic Runtime，Copilot Chat → M365 Copilot 编排器。

两个事实让这成为一个**不可逆决策**：2026-10 时直接点 New agent 按钮建出的是 GitHub Copilot harness（Standard 藏在下拉菜单或 "Other ways to build" 最后一项），现行界面以菜单上的 Powered by 为准；harness **创建后不能互转**（本轮未见官方变更说明），换 harness 等于重新架构。

## 选项分析

### 选项 A: Standard

- **优势**：按 topics / 触发条件 / 分支走，可预测、低延迟；渠道最全；可选模型（OpenAI、Anthropic 两族）；Agents 列表标注"包含在 M365 Copilot 许可内、无额外 Credits"；Power Automate 能经 Copilot Studio Connector 调它；可挂上传文件、SharePoint 等知识源
- **劣势**：不擅长长任务、多步拆解与文件产出；浏览器里的 managed app 调不到它（Copilot Studio connector 官方不支持 Microsoft Copilot harness，Work IQ `agentId` 被忽略）
- **适用条件**：一问一答、路径能写清、上下文有边界、要快要稳要费用可控——如知识库问答（本库 Teams 知识库 agent 即此类）

### 选项 B: Microsoft Copilot harness（原 GitHub Copilot harness）

- **优势**：给目标后自己拆步骤、跨 connector / 知识 / MCP / connected agent 调工具、失败重试或换路径；原生读写 Word / Excel / PowerPoint / PDF；支持 Skills 与 Memory；任务跑在 Copilot Studio 管控的沙箱里（2026-10 观察到带 Bash 容器与文件系统）
- **劣势**：全程按 Copilot Credits（构建、测试、评测、运行都计费，M365 Copilot 许可不豁免）；简单任务会"想太多"——更长延迟、更多 Credits、结果不更好；Connector、协议（只回流式）、应用三层都堵住，程序调不到；渠道少（SharePoint、Direct Line 等暂不可用，MCP / A2A client 仅 Preview）；沙箱实现官方未公开
- **适用条件**：长、多步、多产出的重活，作为"用户直接对话的助手"或"后台 workflow 的执行者"

### 选项 C: Customer Conversation harness

- **优势**：唯一原生面向语音——同一个 agent 接网站聊天与电话号码，指令可分别写 Speech 与 Chat 模态；多 agent 架构、各子 agent 有自己的转人工路径，答不了转人工；可调 connector / 知识 / MCP / connected agent，支持 Skills 与 Memory
- **劣势**：Credits 计费；面向外部客户，网站聊天要 iframe / Direct Line，被 managed app 的 CSP 挡住（推断，未实测）
- **适用条件**：对外客服、联络中心类场景，不用于员工内部助手

### 已移出现行列表：Copilot Chat（声明式 agent，2026-10 口径）

2026-10 时它是第四个选项：包含在 M365 Copilot 许可内，给 M365 Copilot Chat 挂企业知识即可、零运行时运维；由 M365 Copilot 编排器执行、不能选模型，不在 Dataverse `bot` 表里，仅限内部使用，程序调不到。官方 harness 页面现已不列它；声明式 agent 本身现在是否仍按这套方式工作，本轮没有核对。

## 决策结论

- **选择**：按**任务的重量**选，并先过一条调用入口的硬约束。短、能写清、要快要稳 → Standard（默认）；长、多步、多产出 → Microsoft Copilot harness；对外语音与聊天客服 → Customer Conversation。组合用法：Microsoft Copilot harness 定时在后台做重活、结果写进数据表，Standard 在前台高并发回答，两者经共享数据解耦。
- **理由**：harness 决定的是能力、计费与调用入口三件事，而它们都随"任务重量"同向变化——越重越自主、越贵、越难被程序调用。能用的 Standard agent 不必迁移。
- **放弃理由**：要从应用里同步调用 agent，只有 Standard 可选——经 Copilot Studio connector 的 `ExecuteCopilotAsyncV2`、填占位 `notificationUrl`（2026-12-28 对照复测确认；10-28 的"四种都调不到"是漏填该参数的误判）；Microsoft Copilot harness 只能经 workflow 异步中转，或让人在 Teams / M365 Copilot 里直接用。
- **前提假设**：渠道、计费与调用入口变化很快（2026-11 官方已把 harness 从四种调整为三种）；Microsoft Copilot harness 的 MCP / A2A 暴露若 GA，或 Work IQ `agentId` 开始生效，"调用入口"一维需要复核。

## 影响范围

- **受影响的概念**：[[copilot-studio]]（调用边界、存储模型只对 Standard 等由 Copilot Studio 运行时执行的 agent 成立）、[[copilot-managed-runtime]]（问答后端只能选 Work IQ / Azure OpenAI）
- **受影响的方法**：（暂无）

## 验证状态

- **验证方式**：官方文档 + 门户实操 + 从 managed app 调用的对照实验
- **当前状态**：部分验证
- **验证证据**：Standard 已在本库两个 agent 上实测（Teams 知识库 agent 发布可用；2026-12-28 一次性测试应用里经 Copilot Studio connector 同步调用成功，10-28 的"调不到"是漏填 notificationUrl）；Microsoft Copilot harness 不能经 connector 调用来自官方文档；GitHub Copilot（现 Microsoft Copilot）harness 的"想太多"、计费与 Customer Conversation 的渠道限制来自官方文档与菜单标注，未在本库实测

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[copilot-studio-harness-selection-c01]] harness 建后不能互转，是建 agent 时唯一的不可逆选择——官方现列 Microsoft Copilot、Customer Conversation、Standard 三种（可用 · active）
- [[copilot-studio-harness-selection-c02]] 按任务重量选——简单任务用重 harness 会"想太多"，能用的 Standard 不必迁移；重活放 Microsoft Copilot harness（原 GitHub Copilot harness）在后台跑，经共享数据与前台 Standard 解耦（可用 · active）
- [[copilot-studio-harness-selection-c03]] "能否被应用同步调用"又是区分 harness 的一维——标准 harness 经 Copilot Studio Connector 的 ExecuteCopilotAsyncV2 能同步拿回答（占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用；10-28 的"对所有 harness 都是否"是漏填参数的误判（已验证 · active）
- [[copilot-studio-harness-selection-c04]] 各 harness 放进"harness 自己搭还是现成 × runtime 自己运营还是托管"矩阵并不在同一格——Microsoft Copilot harness（原 GitHub Copilot harness）是现成 harness + 平台托管沙箱；2026-10 列出的 Copilot Chat 严格说不是独立 harness，官方现已不单列（待验证 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[agent-harness]]：[[copilot-studio-harness-selection-c01]]、[[copilot-studio-harness-selection-c02]]、[[copilot-studio-harness-selection-c03]]、[[copilot-studio-harness-selection-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c02）
- 2026-12-28：/revalidate——copilot-studio-harness-selection-c03 修订：能否被应用同步调用重新区分 harness（Standard 可以，Microsoft Copilot harness 不行）；劣势、放弃理由、验证证据同步
- 2026-11-24：/revalidate——按官方 harnesses-overview 修订：现列三种 harness（Microsoft Copilot、Customer Conversation、Standard），背景加现行口径说明，"New agent 默认 harness"一条修订；四种口径下的选项与实测保留作记录。
- 2026-11-24：按用户要求统一口径——背景、选项、决策结论、验证状态与三条 Claim 标题改为三种 harness：GitHub Copilot 改称 Microsoft Copilot harness（职责对应），Copilot Chat 移出现行选项并保留 2026-10 的记录；2026-10 实测结论注明当时是四种。

## 关联概念

- [[agent-harness]] — `uses` Copilot Studio 里怎么选 harness
- [[copilot-studio]] — `belongs-to` Copilot Studio 里建 agent 时的 harness 选型：定义在同一处、执行在三套服务里、建后不能互转
- [[foundry-agent-type-selection]] — `contrasts` 同为微软 agent 选型，Foundry 以 Runtime 归属为主线，Copilot Studio 以任务重量为主线

## 关联方法

（暂无）

## 来源

- [[Copilot-Studio系列03：四种Harness对比与选型]] — 四种 harness、菜单对照、按重量选、调用边界、沙箱已知与未知
- [[Copilot-Studio系列07：如何确认是Agent在回答]] — Copilot Chat 声明式 agent 对照
- [[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]] — Standard 知识库 agent 的完整落地
- [[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]] — GitHub Copilot harness 三层被堵
- [[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]] — 当时判为四种 harness 都调不到；2026-12-28 对照复测更正：漏填 notificationUrl，Standard 可以同步调用
- [[Foundry-Agent与Copilot-Studio的选型]] — 与 Foundry Agent 的层级对比
- [[Agent基础设施系列04：Framework层与三层串联]] — 四种 harness 在三层锁定矩阵中的位置（2026-11-02）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 copilot-studio-harness-selection `part-of` copilot-studio；去掉关系 copilot-studio-harness-selection `extends` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 293d4129
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜新增关系 copilot-studio-harness-selection `belongs-to` copilot-studio；去掉关系 copilot-studio-harness-selection `part-of` copilot-studio｜—｜决策归属改用 belongs-to：决策不是概念的组成部分，单独成一种不传递的关系（用户裁决 2026-12-23）｜校验 0632fe8b
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[copilot-studio-harness-selection]] `contrasts` [[foundry-agent-type-selection]]｜—｜批准关系 [[copilot-studio-harness-selection]] `contrasts` [[foundry-agent-type-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0632fe8b
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 copilot-studio-harness-selection `uses` agent-platform｜—｜改为候选 [[copilot-studio-harness-selection]] `uses` [[agent-platform]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 aaf3a1f7
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 copilot-studio-harness-selection `uses` agent-platform｜—｜退役 [[copilot-studio-harness-selection]] `uses` [[agent-platform]]：说明是归属不是使用，已有 belongs-to copilot-studio（2026-12-28 /evolve-wiki 逐条确认）｜校验 99bdfeed
