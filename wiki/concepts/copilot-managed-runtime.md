---
title: "Copilot Managed Runtime"
created: "2026-10-29"
updated: "2026-12-29"
tags:
  - wiki
  - concept
  - azure
  - copilot-managed-runtime
  - managed-apps
  - hosting
aliases:
  - "Copilot Managed Runtime（M365 企业内 SPA 托管平台）"
  - "Microsoft Copilot Managed Runtime"
  - "Managed Apps"
  - "managed app"
related:
  - "[[agent-platform]]"
  - "[[agent-runtime]]"
  - "[[copilot-studio]]"
  - "[[azure-copilot-ecosystem]]"
  - "[[copilot-studio-harness-selection]]"
  - "[[agent-sandbox]]"
  - "[[credential-out-of-sandbox]]"
  - "[[generation-evaluation-separation]]"
---

# Copilot Managed Runtime（M365 企业内 SPA 托管平台）

## 摘要

Copilot Managed Runtime（Preview）是 Copilot Studio 的 Create apps、Copilot Cowork、Copilot Code 以及 `ms` CLI/SDK 写出的应用共同的运行环境，用户入口是 `managedapps.cloud.microsoft`。它是 Microsoft 365 侧的"企业内部 SPA 托管 + 治理"平台：替你承担 Entra 登录、按人/组分享、Conditional Access、DLP 与管理后台可见性；你放弃自有域名、任意后端运行时与网络层控制，后端只能经 Connector。它**不是** Azure Managed Applications，也不是 App Service / Container Apps 的包装层。

本库的认识来自把一个个人知识库静态站点部署成 managed app 并做完六个阶段的路线图：零 Connector 的分析页面、App state 存个人数据、本地检索 + Work IQ / Azure OpenAI 的问答、尝试接 Copilot Studio agent 失败，以及部署后的内容缓存与深链问题。核心心智模型是**宿主中介沙箱**：应用被宿主装进 iframe、被 CSP 收紧到 self，唯一出口是交给宿主的 JSON-RPC。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[copilot-managed-runtime-c01]] Managed Runtime 是企业内部交互应用的托管层——平台承担身份、分享与治理，代价是没有自有域名、后端只能靠 Connector、需额外许可（可用 · active）
- [[copilot-managed-runtime-c02]] 平台把"发布"和"扩散"分开管——新应用默认私有、无需管理员审批是设计；三条认证链路各管一段，凭据都不进仓库（已验证 · active）
- [[copilot-managed-runtime-c03]] 宿主中介沙箱——应用被装进两层 iframe、放在独立 usercontent 子域名下，CSP 把 fetch / 外部 iframe / Worker / CDN 全部限制为 self，唯一出口是交给宿主的 JSON-RPC `http/send`（已验证 · active）
- [[copilot-managed-runtime-c04]] SDK 不直接发请求而是经宿主调 Connector——只在宿主里可用，宿主外调用既不返回也不报错；能在构建期算的不放运行期（已验证 · active）
- [[copilot-managed-runtime-c05]] 在 managed app 里调 AI 只能经 Connector——Work IQ Copilot MCP、Azure OpenAI Connector、Copilot Studio Connector 都走得通（标准 harness 的已发布 agent 用 ExecuteCopilotAsyncV2，notificationUrl 填占位值即可同步拿到回答）；回答只有纯文本，引用靠提示词约定输出协议（已验证 · active）
- [[copilot-managed-runtime-c06]] 只给本应用用的个人数据放 App state，要与 agent 或流程共享才用 Dataverse——App state 默认全员共享，必须手改 schema 加 perUser（已验证 · active）
- [[copilot-managed-runtime-c07]] 每接一个 Connector 过七关——白名单、返回类型、连接参数、allowedActions、首次授权、宿主外悬空、部署超时；其中两关"状态正常但其实不通"（已验证 · active）
- [[copilot-managed-runtime-c08]] 判断一个功能要不要放进 managed app，只问它是否需要知道"你是谁"，或需要一把不能放进前端的凭据（待验证 · active）
- [[copilot-managed-runtime-c09]] 平台按路径缓存应用的静态文件——带内容哈希的代码会换新，固定路径的内容文件不会；内容 URL 要带内容同步版本号（已验证 · stale）
- [[copilot-managed-runtime-c10]] 外层地址里的 hash 和查询串传不进宿主新建的 iframe——深链只能打开应用首页，改应用代码也绕不过去（已验证 · stale）
- [[copilot-managed-runtime-c11]] 创作入口再多，产物都是同一种静态 SPA、跑在同一个宿主里——Copilot Studio 生成的应用和手写的 React 应用在能力和限制上没有本质差别；"看起来像静态网站"是因为托管的确实是静态资源，只是前面多了一层身份与治理壳（可用 · active）
- [[copilot-managed-runtime-c12]] SharePoint 和 Managed Runtime 不在同一层——SharePoint 既是内容平台，也是 Managed Runtime 的数据源；能加 SharePoint Connector 不等于用户能读任意站点（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-platform-c01]] 微软的三种托管 agent platform 打包的层数不同——Copilot Studio 三层全包、Foundry 的 Prompt Agent 全包而 Hosted Agent 只托管 runtime、Copilot Managed Runtime 托管的是应用而不是 agent；Agent 365 只做狭义 platform（待验证 · active）
- [[azure-copilot-ecosystem-c10]] 生态里补上了"低代码构建"与"应用托管"两层——Copilot Studio 造 agent / workflow / app，app 跑在 Copilot Managed Runtime 上；浏览器里的 app 能经 Copilot Studio Connector 同步调标准 harness 的 agent，也可以靠共享数据或"人直接用 agent"衔接（2026-12-28 复测改写，原写"调不到 agent"）（已验证 · active）
- [[copilot-studio-c06]] 浏览器里的 managed app 能同步调标准 harness 的已发布 agent（ExecuteCopilotAsyncV2 + 占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用、Copilot Chat 未测；反方向——人在 Teams / M365 Copilot 里直接问 agent——仍是常规用法（已验证 · active）

**说明本页关联的 Claim**

- 本页 `implements` [[agent-platform]]：[[agent-platform-c01]]
- 本页 `implements` [[credential-out-of-sandbox]]：[[copilot-managed-runtime-c03]]
- 本页 `part-of` [[microsoft-ai-ecosystem]]：[[azure-copilot-ecosystem-c10]]
- [[copilot-studio]] `uses` 本页：[[copilot-managed-runtime-c11]]、[[copilot-studio-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 9 条：确认 7（c01 c02 c04 c06 c07 c11 c12）、修订 2（c03 CSP 补管理员可放宽；c05 Copilot Studio Connector 带占位 notificationUrl 可同步调标准 harness agent，2026-12-28 对照复测 n=3 推翻 10-27 结论）
- 2026-11-24：/extract-knowledge 厚度补抽第二批：Copilot Managed Runtime 系列 01 +2（入口多但产物同一与"像静态网站"的原因、SharePoint 的两种角色）。
- 2026-10-26：harvest 首提为边界候选（新产品域，单批次 01/02），HOLD 复核阈值"真实应用落地"。
- 2026-10-27~28：系列扩到 12 篇，MR07~12 即本库 managed app 的真实落地，阈值命中；仍属产品而非基础技术概念，升级为待复核。
- 2026-10-28：MR05 路线 ①（Copilot Studio Connector 调 Standard agent）与"Work IQ agentId 可行"被 MR10 推翻，原文已更正；本页只收更正后的结论。
- 2026-10-29：建页（用户 AskUserQuestion 裁决"两个都建"），同时收入 MR13。`host-mediated-sandbox` 与 `internal-app-hosting-selection` 未单独建页，作 Claim 收入，登记 HOLD。
- 2026-12-29：Loop⑥ 复核 2 条，均待定——[[copilot-managed-runtime-c09]]（静态内容缓存）官方文档只写平台自管 service worker、未写缓存规则；[[copilot-managed-runtime-c10]]（深链进不了 iframe）官方架构文档只有旁证，官方仓库功能请求 #17 仍 open、贡献者称 2027 年初支持深链，届时须重查。另见：官方概览页现写 Copilot Managed Runtime "remains generally available"，本页摘要的 Preview 字样待核对后改。

## 关联概念

- [[agent-platform]] — `implements` M365 侧托管应用的平台，替你承担身份、分享与治理
- [[microsoft-ai-ecosystem]] — `part-of` 微软 AI 生态里 Microsoft 365 侧的应用托管这一层
- [[copilot-studio-harness-selection]] — `constrains` 应用只能经 Connector 出站，"能否被应用同步调用"因此成为区分 harness 的一维：Standard 经 Copilot Studio connector 可以（填占位 notificationUrl），Microsoft Copilot harness 不行（2026-12-28 复测更正）
- [[generation-evaluation-separation]] — `uses` "调用成功 ≠ agent 接手"的判定沿用指纹 + 对照的验证纪律（候选）
- [[credential-out-of-sandbox]] — `implements` 用浏览器宿主中介（两层 iframe + CSP + JSON-RPC 唯一出口）实现"凭据不进沙箱、只在受控出口注入"
- [[agent-runtime]] — `implements` 托管运行时是 agent runtime 的一种实现

## 来源日记

- [[2026-10-26-周一]] — 学习 Copilot Studio 发布环境 managed app，01 选型与 02 实操部署成文
- [[2026-10-28-周三]] — 10~12 成文：agent 调用走不通、Azure OpenAI 后端、方案回顾
- [[2026-10-29-周四]] — 13 成文：内容缓存与深链
- [[Copilot-Managed-Runtime系列01：托管环境对比与选型]] — 定位、七维对比、选型决策树
- [[Copilot-Managed-Runtime系列02：实战部署与权限解析]] — 三条认证链路、权限模型、静态站改造与踩坑
- [[Copilot-Managed-Runtime系列03：宿主沙箱与安全边界]] — 两层 iframe、CSP、JSON-RPC 方法表
- [[Copilot-Managed-Runtime系列04：SDK与数据接入]] — CLI / SDK / 宿主三层、data-source、ms app dev
- [[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]] — 调 AI 的路线全景
- [[Copilot-Managed-Runtime系列06：参考应用拆解与功能模式]] — 一个已上线应用的九个模式
- [[Copilot-Managed-Runtime系列07：零Connector的分析页面]] — 构建期五个 JSON 撑起四个分析页
- [[Copilot-Managed-Runtime系列08：用App-state保存用户数据]] — Dataverse 被 DLP 挡住、App state 与 perUser
- [[Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答]] — 本地检索、输出协议、剥六层
- [[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]] — 三次尝试与误判
- [[Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型]] — API Key 共享连接、allowedActions、两后端对比
- [[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]] — 后端与存储选型、Connector 七关、平台边界
- [[Copilot-Managed-Runtime系列13：静态内容缓存与深链限制]] — 按路径缓存与版本号、深链不传入

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 copilot-managed-runtime `part-of` microsoft-ai-ecosystem；去掉关系 copilot-managed-runtime `part-of` azure-copilot-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 ea4ab78a
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜新增关系 copilot-managed-runtime `implements` agent-runtime｜—｜新增关系 [[copilot-managed-runtime]] `implements` [[agent-runtime]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d3140f27
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[copilot-managed-runtime]] `implements` [[agent-runtime]]｜—｜批准关系 [[copilot-managed-runtime]] `implements` [[agent-runtime]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d3140f27
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[copilot-managed-runtime]] `constrains` [[copilot-studio-harness-selection]]｜—｜批准关系 [[copilot-managed-runtime]] `constrains` [[copilot-studio-harness-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d3140f27
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜去掉关系 copilot-managed-runtime `contrasts` agent-runtime｜—｜退役关系 [[copilot-managed-runtime]] `contrasts` [[agent-runtime]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e3bde646
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[copilot-managed-runtime]] `contrasts` [[agent-sandbox]]｜—｜批准关系 [[copilot-managed-runtime]] `contrasts` [[agent-sandbox]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e3bde646
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 copilot-managed-runtime `uses` generation-evaluation-separation｜—｜改为候选 [[copilot-managed-runtime]] `uses` [[generation-evaluation-separation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f6a66a13
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜新增关系 copilot-managed-runtime `implements` credential-out-of-sandbox；去掉关系 copilot-managed-runtime `contrasts` agent-sandbox；去掉关系 copilot-managed-runtime `contrasts` credential-out-of-sandbox｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 f7bd02ec
