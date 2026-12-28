---
title: "微软 AI 三支柱怎么选与组合"
created: "2026-11-08"
updated: "2026-11-24"
tags:
  - wiki
  - decision
  - azure
  - copilot-studio
  - foundry
  - github-copilot
decision_status: "active"
related_concepts:
  - "[[azure-copilot-ecosystem]]"
  - "[[copilot-studio]]"
  - "[[foundry-agent-service]]"
  - "[[github-copilot]]"
  - "[[entra-agent-id]]"
related_methods: []
---

# 微软 AI 三支柱怎么选与组合

## 背景

客户做 AI 方案时最常问"该用 Copilot Studio 还是 Foundry"，有时还会把 GitHub Copilot 一起拿来比。这三个产品不在同一层：Copilot Studio 是 Power Platform 上的 SaaS 构建产品，Foundry Agent Service 是 Azure 上的 PaaS agent 运行时，GitHub Copilot 是开发者与代码平台上的 coding agent。真实的问题不是三选一，而是**每一层用谁、接缝处走哪条官方支持的路**。这张决策页把选型拆成三刀：用户从哪里进来、谁来长期维护、大脑要不要自己控制；再列出接缝上的硬约束和常见组合。

语音与数字人怎么构建另见 [[voice-agent-build-approach]]，Foundry 内部的 Prompt / Hosted 选型另见 [[foundry-agent-type-selection]]，Copilot Studio 内部的 harness 选型另见 [[copilot-studio-harness-selection]]。

## 选项分析

### 选项 A: Copilot Studio

- **优势**：业务团队与 fusion team 自己就能建和改；1000+ Connector、DLP、环境现成；员工在 M365 Copilot / Teams 里直接用；有 M365 Copilot 许可的内部用户用 Standard agent 可豁免 Credits（以租户计费设置为准）
- **劣势**：运行时是黑盒；harness 建后不能互转；浏览器里的 managed app 只能同步调 Standard harness 的 agent（要填占位 notificationUrl，2026-12-28 复测）；按 Copilot Credits 计费，Microsoft Copilot harness（原 GitHub Copilot harness）不豁免；ALM 走 Solutions，与工程团队的 Git 流程是两套
- **适用条件**：最终用户是员工、入口在 M365 / Teams、由业务团队长期维护、需要大量企业系统连接

### 选项 B: Foundry Prompt Agent（含 Prompt Agent + Microsoft Copilot harness）

- **优势**：Foundry 替你运行，内容安全、审计、成本追踪开箱即用；按 Azure 用量计费、成本透明；Git、IaC、评测、tracing 一整套；可私网；Voice Live 可以直接绑定它（2026-12-28 复核：Hosted Agent 现在也能接 Voice Live，不再只认 Prompt Agent）；换上 Copilot harness 就有 skills、托管执行、文件、子 agent
- **劣势**：需要专业开发者；planner 不可自定义；企业系统连接要用 MCP / 工具自己接；发布到 M365 要管理员审批，关闭公网的 project 不能从 portal 发布
- **适用条件**：由平台团队维护、要工程化与成本透明、要接 Voice Live、不需要自己控制 agent loop

### 选项 C: Foundry Hosted Agent

- **优势**：任意框架、任意模型；每 session 一个 VM 级隔离沙箱，有持久文件系统；planner、记忆、状态全部自控；已 GA
- **劣势**：内容安全与内层可观测性要自己补；按 session 活跃时长计算力，闲置保温也计费；没有 warm pool；语音要走 `invocations_ws`，WebSocket 帧上限 1 MB、单连接约 30 分钟需按重连协议设计
- **适用条件**：出现自定义 planner、长期记忆、显式状态机、复杂多 agent、审批节点、跨模型路由任一信号

### 选项 D: GitHub Copilot（开发者侧）

- **优势**：agent 本来就在 PR 里，代码托管、评审、Actions、安全扫描、身份、度量都在同一平台；同一套 Copilot harness 也能经 SDK 嵌进自己的程序，或以 Foundry 托管 harness 跑业务 agent
- **劣势**：面向开发者与代码，不是面向业务用户的 agent 构建产品；执行位置多，排查多一层；预览功能多
- **适用条件**：开发者生产力、代码平台上的自动化（Automations、Agentic Workflows）、团队已在 GitHub Enterprise + Entra / Intune 上

## 决策结论

- **选择**：分层组合，按三刀切——
  1. **入口**：员工在 M365 / Teams → 先看 Copilot Studio；来电 → 有 D365 Contact Center 走 Copilot Studio 语音，否则 Voice Live + Foundry + ACS；网页 / App / 数字人 → 语音与形象走 Azure Speech（Voice Live），大脑可以是任一边；自有产品后端、外部客户 → Foundry；开发者与代码 → GitHub Copilot
  2. **维护者**：业务团队长期维护 → Copilot Studio；平台团队维护 → Foundry
  3. **大脑控制权**：不需要自己控制 → Copilot Studio 的 harness 或 Foundry Prompt Agent（要 skill 就加 Copilot harness）；需要自定义 planner、长期记忆、非微软模型 → Foundry Hosted Agent
- **理由**：三个产品的构建者、计费、治理地基都不同，按"产品功能清单"对比会掩盖真正的分界；入口决定哪些产品根本不在候选里，维护者决定平台归属，大脑控制权决定运行时归属
- **放弃理由**：不做"统一到一个平台"——大企业里三者常同时存在、分属不同团队；不按功能多少选——接缝处的硬约束比功能差异更决定成败
- **前提假设**：Copilot Studio 的语音、程序化调用、多数渠道仍只在 Standard harness 上；Copilot harness in Foundry 仍是公开预览。任一变化（尤其 Ignite 后）需重评

## 影响范围

- **受影响的概念**：[[azure-copilot-ecosystem]]（三支柱分工）、[[copilot-studio]]、[[foundry-agent-service]]、[[github-copilot]]
- **受影响的方法**：（暂无）

## 验证状态

- **验证方式**：客户方案中按三刀做选型，事后回填实际选择与踩坑
- **当前状态**：文档验证（官方文档与产品页核对），客户实践待回填
- **验证证据**：[[Foundry-Agent与Copilot-Studio的选型]]

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[microsoft-ai-pillars-selection-c01]] 三支柱不在同一层，选型第一刀按用户入口切——入口决定哪些产品根本不在候选里（待验证 · active）
- [[microsoft-ai-pillars-selection-c02]] 谁来长期维护就选谁的平台——业务团队维护选 Copilot Studio，平台团队维护选 Foundry（待验证 · active）
- [[microsoft-ai-pillars-selection-c03]] 接缝处的硬约束比功能差异更决定成败——managed app 调 agent、数字人渲染、私网发布各只有一条官方路，Voice Live 接 agent 则按 Prompt 与 Hosted 分两种接法、都要 Entra 认证（已验证 · active）
- [[microsoft-ai-pillars-selection-c04]] 大脑控制权分三档——不自控走 Copilot Studio 或 Prompt Agent，要 skill 不想持有 harness 加 Copilot harness，要改 loop 才上 Hosted（可用 · active）
- [[microsoft-ai-pillars-selection-c05]] 最常见的是三种组合——员工 + 客户双侧、重活下沉到 Foundry、同一个 agent 两个入口（待验证 · active）
- [[microsoft-ai-pillars-selection-c06]] GitHub Copilot 在客户方案里的位置是开发者侧与代码平台——选型先问代码托管在哪、身份与设备用什么（可用 · active）
- [[microsoft-ai-pillars-selection-c07]] 和客户第一次沟通先问三个问题——用户从哪里进来、谁来建和维护、已经有哪些许可和底座（待验证 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[copilot-studio]]：[[microsoft-ai-pillars-selection-c02]]、[[microsoft-ai-pillars-selection-c04]]
- 本页 `uses` [[github-copilot]]：[[microsoft-ai-pillars-selection-c06]]
<!-- CLAIMS:END -->

## 关联概念

- [[microsoft-ai-ecosystem]] — `belongs-to` 三支柱分工的选型落地
- [[copilot-studio]] — `uses` 选项 A 的产品
- [[foundry-agent-service]] — `uses` 选项 B、C 的产品
- [[github-copilot]] — `uses` 选项 D 的产品

## 关联方法

- （暂无）

## 来源

- [[Foundry-Agent与Copilot-Studio的选型]] — 分层、技术差异、硬约束、可任选场景、决策树、前期决策清单
- [[GitHub-Copilot系列01：产品全景与竞争格局]] — GitHub Copilot 的定位与选型问题

## 冲突与演进

- 2026-12-28：/revalidate——c03 含义修订：Voice Live 接 agent 按 Prompt / Hosted 分两种接法，不再"只有一条官方路"（与 foundry-agent-service-c04 一致）
- 2026-12-28：/revalidate——前提假设"Voice Live agent 绑定仍只认 Prompt Agent"已不成立（foundry-agent-service-c04 含义修订）；从前提里删去，选项描述同步，决策结论不变
- 2026-12-28：/revalidate——复核 2 条：确认 1（c04）、修订 1（c06）
- 2026-12-28：/revalidate——c03 修订：managed app 只能同步调标准 harness 的 agent（2026-12-28 复测）；劣势同步

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 microsoft-ai-pillars-selection `constrains` entra-agent-id｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 68534d42
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 microsoft-ai-pillars-selection `part-of` microsoft-ai-ecosystem；去掉关系 microsoft-ai-pillars-selection `part-of` azure-copilot-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 3e2d0a7c
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜新增关系 microsoft-ai-pillars-selection `belongs-to` microsoft-ai-ecosystem；去掉关系 microsoft-ai-pillars-selection `part-of` microsoft-ai-ecosystem｜—｜决策归属改用 belongs-to：决策不是概念的组成部分，单独成一种不传递的关系（用户裁决 2026-12-23）｜校验 aadee79f
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[microsoft-ai-pillars-selection]] `uses` [[foundry-agent-service]]｜—｜批准关系 [[microsoft-ai-pillars-selection]] `uses` [[foundry-agent-service]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 aadee79f
