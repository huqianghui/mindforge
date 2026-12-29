---
title: "Copilot Studio"
created: "2026-10-29"
updated: "2026-12-29"
tags:
  - wiki
  - concept
  - azure
  - copilot-studio
  - power-platform
  - agent
aliases:
  - "Copilot Studio（微软低代码 agent 构建产品）"
  - "Microsoft Copilot Studio"
  - "Power Virtual Agents"
  - "MCS"
related:
  - "[[agent-platform]]"
  - "[[agent-harness]]"
  - "[[azure-copilot-ecosystem]]"
  - "[[copilot-managed-runtime]]"
  - "[[copilot-studio-harness-selection]]"
  - "[[foundry-agent-type-selection]]"
  - "[[generation-evaluation-separation]]"
  - "[[github-copilot]]"
  - "[[foundry-agent-service]]"
  - "[[voice-agent-build-approach]]"
  - "[[entra-agent-id]]"
---

# Copilot Studio（微软低代码 agent 构建产品）

## 摘要

Copilot Studio 是盖在 Power Platform 地基上的 AI 构建产品，能造三类东西：**agent、workflow、app**。三者共享环境、Dataverse、Connector 与 DLP 这层地基，但运行时各不相同——agent 由所选 harness 决定跑在经典运行时、Agentic Runtime 还是 M365 Copilot 编排器里，app 跑在 [[copilot-managed-runtime]] 上。治理横跨 Microsoft 365 与 Power Platform 两个 admin center。

它在本库的意义来自一次完整实践：给一个知识库 managed app 接 Copilot Studio agent 作问答后端，当时判为四种 harness 从浏览器里都同步调不到（2026-12-28 对照复测推翻：标准 harness 的已发布 agent 用 ExecuteCopilotAsyncV2 填占位 notificationUrl 即可同步拿到回答，当时漏填了这个参数），期间一度误判"可行"；最后反过来，把同一批文章做成知识库 agent 发布到 Teams，由人直接使用。由此沉淀出三类知识：agent 的存储模型（Dataverse 行、YAML 配置）、调用边界（谁能调到 agent），以及"怎么确认真是 agent 在答"的验证方法。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[copilot-studio-c01]] Power Platform 是地基和管理平面，Copilot Studio 是盖在上面的一个产品——agent、workflow、app 共享地基，不共享运行时（可用 · active）
- [[copilot-studio-c02]] 环境是租户内的隔离容器——开发者环境不活动会先禁用再删除；环境所在区域会影响功能可用性，抢先体验区不适合放给别人用的 agent（可用 · active）
- [[copilot-studio-c03]] 一个连接池、三种用法——app、agent、workflow 共用连接与 DLP，区别在用谁的身份调；企业租户多数 Connector 被阻止，选型先查允许列表（可用 · active）
- [[copilot-studio-c04]] agent 没有自己的数据库——它是环境 Dataverse 里 `bot` 表的一行，指令、topic、知识文件是 `botcomponent` 行；程序化修改要直接改这些行，模拟键入会把 YAML 写坏（已验证 · active）
- [[copilot-studio-c05]] 发布依赖渠道、渠道依赖认证——Microsoft 认证下只剩 Teams、SharePoint、M365 Copilot 这类微软渠道；勾选"在 M365 Copilot 中可用"决定它能否在 M365 Copilot 里用（不勾只在 Teams 里），实测勾选后才有用来拼对话链接的 titleId（已验证 · active）
- [[copilot-studio-c06]] 浏览器里的 managed app 能同步调标准 harness 的已发布 agent（ExecuteCopilotAsyncV2 + 占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用、Copilot Chat 未测；反方向——人在 Teams / M365 Copilot 里直接问 agent——仍是常规用法（已验证 · active）
- [[copilot-studio-c07]] 判断回答确实来自某个 agent，要用只有 agent 指令才会产生的指纹，问不带格式要求的裸问题，并设"直接用 agent""不经过 agent"两组对照；挂了知识源的 agent，拒答测试题要先确认不在资料里（已验证 · active）
- [[copilot-studio-c08]] 知识库 agent 要关掉 Allow ungrounded 与 Web Search，并把拒答句写进 Fallback topic——检索为空时不走生成，指令里的拒答句不会出现（已验证 · active）
- [[copilot-studio-c09]] 上传文件类知识源一次提交几百个会在服务端留下空内容行——每批约 45 个，以 `filedata_name` 是否有值判断真的传完（已验证 · stale）
- [[copilot-studio-c10]] Copilot Chat 声明式 agent 不是"轻量版 Standard"——它不在 Dataverse `bot` 表里、由 M365 Copilot 编排器执行、不能选模型（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-harness-c06]] Copilot Studio 把 harness 与 runtime 打包出售——选 harness 即选 runtime，依赖管理被扩展点取代（可用 · active）
- [[agent-platform-c01]] 微软的三种托管 agent platform 打包的层数不同——Copilot Studio 三层全包、Foundry 的 Prompt Agent 全包而 Hosted Agent 只托管 runtime、Copilot Managed Runtime 托管的是应用而不是 agent；Agent 365 只做狭义 platform（待验证 · active）
- [[azure-copilot-ecosystem-c10]] 生态里补上了"低代码构建"与"应用托管"两层——Copilot Studio 造 agent / workflow / app，app 跑在 Copilot Managed Runtime 上；浏览器里的 app 能经 Copilot Studio Connector 同步调标准 harness 的 agent，也可以靠共享数据或"人直接用 agent"衔接（2026-12-28 复测改写，原写"调不到 agent"）（已验证 · active）
- [[azure-copilot-ecosystem-c11]] 微软 AI 技术栈有三个支柱——GitHub Copilot（开发者与代码平台）、Copilot Studio（Power Platform 上的 SaaS 构建）、Foundry Agent Service（Azure 上的 PaaS 运行时）；三者共享 Copilot harness，身份都落在 Entra（Copilot Studio 创建 agent 时自动得到 Agent ID，Foundry agent 发布为 Agent Application 时得到专属服务主体），选型是分层组合而不是站队（可用 · active）
- [[copilot-managed-runtime-c11]] 创作入口再多，产物都是同一种静态 SPA、跑在同一个宿主里——Copilot Studio 生成的应用和手写的 React 应用在能力和限制上没有本质差别；"看起来像静态网站"是因为托管的确实是静态资源，只是前面多了一层身份与治理壳（可用 · active）
- [[entra-agent-id-c14]] 微软自己的产品用法不同——Copilot Studio 用一个微软发布的全局 blueprint 派生所有 agent，Foundry 给每个 prompt agent 和 hosted agent 配独立 blueprint 与默认实例身份，hosted agent 发布成 Autopilot 时一个 blueprint 才真正雇用多个实例身份（可用 · active）
- [[foundry-agent-service-c04]] Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 对 Prompt 与 Hosted 两类 agent 接法不同，Copilot Studio 调 Foundry agent 要经 connected agent 且须开 Activity 协议，治理在 Entra Agent ID 与 Agent 365 汇合（可用 · active）
- [[harness-engineering-c17]] 选 harness 就是选行为语义——Copilot Studio 三 harness 并存；扩展机制"离模型越近越可移植"（待验证 · active）
- [[microsoft-ai-pillars-selection-c02]] 谁来长期维护就选谁的平台——业务团队维护选 Copilot Studio，平台团队维护选 Foundry（待验证 · active）
- [[microsoft-ai-pillars-selection-c04]] 大脑控制权分三档——不自控走 Copilot Studio 或 Prompt Agent，要 skill 不想持有 harness 加 Copilot harness，要改 loop 才上 Hosted（可用 · active）
- [[voice-agent-build-approach-c04]] 电话入口单独看底座——有 D365 Contact Center、要标准 IVR 走 Copilot Studio 语音 agent，要自定义体验、模型或数据驻留走 Voice Live + ACS（可用 · active）
- [[voice-agent-build-approach-c05]] Copilot Studio 没有内置数字人——只能自建前端拼"转写 → agent → avatar"三段，适合展示、不适合产品级体验（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[foundry-agent-service]]：[[foundry-agent-service-c04]]
- 本页 `contrasts` [[foundry-agent-type-selection]]：[[foundry-agent-service-c04]]
- 本页 `contrasts` [[github-copilot]]：[[azure-copilot-ecosystem-c11]]
- 本页 `contrasts` [[voice-agent-build-approach]]：[[voice-agent-build-approach-c04]]、[[voice-agent-build-approach-c05]]
- 本页 `implements` [[agent-platform]]：[[agent-platform-c01]]
- 本页 `part-of` [[microsoft-ai-ecosystem]]：[[azure-copilot-ecosystem-c10]]、[[azure-copilot-ecosystem-c11]]
- 本页 `uses` [[agent-harness]]：[[agent-harness-c06]]
- 本页 `uses` [[copilot-managed-runtime]]：[[copilot-managed-runtime-c11]]、[[copilot-studio-c06]]
- 本页 `uses` [[entra-agent-id]]：[[entra-agent-id-c14]]
- [[microsoft-ai-pillars-selection]] `uses` 本页：[[microsoft-ai-pillars-selection-c02]]、[[microsoft-ai-pillars-selection-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——冲突检测裁决：c10 措辞改为"Connector 调不到它，Standard 则可以"
- 2026-12-28：/revalidate——复核 7 条：确认 5（c01 地基与共享连接、c03 连接与 DLP 去掉"约九成"、c04 bot / botcomponent 表、c07 指纹对照改为实测经验、c10 声明式 agent 用 Copilot 编排器）、修订 2（c02 补环境清理时间线与早期发布环境现名；c05 含义：勾选"在 M365 Copilot 中可用"只决定 M365 Copilot，不勾也能在 Teams 里用）
- 2026-12-28：/revalidate——c06 修订：managed app 能同步调标准 harness 的已发布 agent（2026-12-28 对照复测推翻 10-27"四种都调不到"）；摘要同步
- 2026-10-26~28：harvest 三轮把 `copilot-studio` 列为边界候选（条件①③满足，②不满足——是产品不是基础技术概念），建议与 `copilot-managed-runtime` 一并裁决。
- 2026-10-28：系列内部自我更正——CS03 / CS05 / CS06 原"Standard 能被应用调用""titleId 可当 agentId"结论被 CS07 的对照实验推翻，已在原文更正；本页只收更正后的结论。
- 2026-10-29：建页（用户 AskUserQuestion 裁决"两个都建"）。触发：系列扩到 8 篇，CS08 是本库自己的 agent 从建到发布的独立案例，沿 [[global-secure-access]] / [[entra-agent-id]] "等到独立案例才建页"的先例。`shared-data-coordination`（模式 A）未单独建页，作第一条 Claim 收入，登记 HOLD。
- 2026-12-21：[[copilot-studio-c06]] 补括注：GitHub Copilot harness 现称 Microsoft Copilot harness
- 2026-12-29：Loop⑥ 复核 2 条——[[copilot-studio-c08]] 确认（官方 Knowledge sources summary 写明关闭 Allow ungrounded 后未用知识源的回合被拦、转 Fallback topic），[[copilot-studio-c09]] 待定（官方只写每 agent 500 个文件上限，未提批量提交失败）。

## 关联概念

- [[agent-platform]] — `implements` 三层全包的托管 agent platform：选 harness 即选 runtime
- [[agent-harness]] — `uses` harness 是建 agent 时的显式选项（官方 2026-11 现列三种：Microsoft Copilot、Customer Conversation、Standard；2026-10 实测时为四种）
- [[microsoft-ai-ecosystem]] — `part-of` 微软 AI 生态里面向低代码构建的那一支（Power Platform 上的 SaaS）
- [[copilot-managed-runtime]] — `uses` Copilot Studio 用 Create apps 生成的应用跑在 Managed Runtime 上
- [[foundry-agent-type-selection]] — `contrasts` Copilot Studio 是 Power Platform 上的 SaaS 构建产品，Foundry Agent Service 是 Azure 上的 agent 运行时，两者不在同一层
- [[generation-evaluation-separation]] — `uses` "指纹 + 两组对照"是验证陈述纪律在 agent 路由上的应用（候选）
- [[copilot-studio-harness-selection]] — `constrains` harness 建后不能互转（2026-10 时新建默认 GitHub Copilot harness，现称 Microsoft Copilot harness），使 harness 选型成为建 agent 时的不可逆决策
- [[github-copilot]] — `contrasts` 同一套 Copilot harness，GitHub Copilot 面向编码与代码平台，Copilot Studio 面向低代码业务 agent
- [[foundry-agent-service]] — `contrasts` Copilot Studio 是 SaaS 构建产品，Foundry 是 PaaS 运行时，不在同一层，常分层组合
- [[voice-agent-build-approach]] — `contrasts` 电话与数字人入口下 Copilot Studio 的能力边界
- [[entra-agent-id]] — `uses` 用一个微软发布的全局 blueprint 派生所有 agent 身份

## 来源日记

- [[2026-10-26-周一]] — 学习 Copilot Studio 的发布环境 managed app，Managed Runtime 01/02 成文
- [[2026-10-28-周三]] — Copilot Studio 系列 05–07 成文，更正 agent 调用结论
- [[2026-10-29-周四]] — 系列 08（Teams 知识库 agent）成文
- [[Copilot-Studio系列01：产品全景与环境]] — 产品全景、两个 admin center、环境类型与不活动清理
- [[Copilot-Studio系列02：Connector与连接]] — 一个连接池三种用法、允许列表、自定义 Connector
- [[Copilot-Studio系列03：四种Harness对比与选型]] — 四种 harness、New agent 菜单对照、调用边界
- [[Copilot-Studio系列04：Agent、Workflow与App的协作]] — 共享数据、同步调用、触发 workflow 三种模式
- [[Copilot-Studio系列05：Agent的存储与标识]] — bot / botcomponent、Solution 与 schema name
- [[Copilot-Studio系列06：Standard-Agent的配置与发布]] — gpt.default YAML、测试面板、渠道与 titleId
- [[Copilot-Studio系列07：如何确认是Agent在回答]] — 指纹 + 两组对照、Copilot Chat 声明式 agent
- [[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]] — 知识文件、分批上传、区域、Fallback topic、agent-as-code
- [[Foundry-Agent与Copilot-Studio的选型]] — 与 Foundry Agent 的四层定位对比

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 copilot-studio `part-of` microsoft-ai-ecosystem；去掉关系 copilot-studio `part-of` azure-copilot-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 6e40d403
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[copilot-studio]] `constrains` [[copilot-studio-harness-selection]]｜—｜批准关系 [[copilot-studio]] `constrains` [[copilot-studio-harness-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6e40d403
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 copilot-studio `uses` generation-evaluation-separation｜—｜改为候选 [[copilot-studio]] `uses` [[generation-evaluation-separation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f6bd60e0
