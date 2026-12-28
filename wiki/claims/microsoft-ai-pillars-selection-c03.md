---
title: "接缝处的硬约束比功能差异更决定成败——managed app 调 agent、数字人渲染、私网发布各只有一条官方路，Voice Live 接 agent 则按 Prompt 与 Hosted 分两种接法、都要 Entra 认证"
id: microsoft-ai-pillars-selection-c03
tags:
  - wiki
  - claim
---

### Claim: 接缝处的硬约束比功能差异更决定成败——managed app 调 agent、数字人渲染、私网发布各只有一条官方路，Voice Live 接 agent 则按 Prompt 与 Hosted 分两种接法、都要 Entra 认证
- **ID**：microsoft-ai-pillars-selection-c03
- **关于**：[[microsoft-ai-pillars-selection]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[copilot-studio-harness-selection]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-10-27｜支持｜[[copilot-studio-harness-selection]]
  - 本人实测｜2026-12-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜n=3 对照：一次性测试应用经 ms app dev 接宿主，ExecuteCopilotAsyncV2('mf_MindforgeAsk', body) 带占位 notificationUrl 两次都同步返回 agent 按指令的回答（17.2 s / 5.8 s，completed 均为 false），不带 notificationUrl 的对照返回 400 Invalid request body——10-27 的"走不通"是漏填这一参数
  - 官方文档｜2026-12-28｜支持｜[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)｜原句：This action returns agent responses synchronously；notificationUrl：Placeholder URL ... The API requires this URL but doesn't use it in synchronous mode；前提是已发布的 agent
  - 官方文档｜2026-12-28｜支持｜[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)｜原句：Hosted agents support two protocols — Responses and Invocations. Voice Live works with both；客户端用 DefaultAzureCredential（Entra）认证
- **复核**：2026-12-28 修订——依据：[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)

> **原论断**：接缝处的硬约束比功能差异更决定成败——managed app 调 agent、Voice Live 绑定、数字人渲染、私网发布都只有一条官方路
>
> **修订说明（2026-12-28 修订）**：原标题写"managed app 调 agent、Voice Live 绑定、数字人渲染、私网发布都只有一条官方路"。2026-12-28 核到官方文档写明 Hosted Agent 的 Responses 与 Invocations 两种协议 Voice Live 都能接，Voice Live 这一项不再只有一条路（与 foundry-agent-service-c04 的含义修订一致）；其余三项不变。
>
> 以下为原记录：
>
> 浏览器里的 managed app 只能同步调标准 harness 的 agent，而且要在 ExecuteCopilotAsyncV2 里填占位 notificationUrl（2026-12-28 复测，原写"同步调不到任何 harness"）；Copilot Studio 的语音只在 Standard harness 上，harness 建后不能互转；Copilot Studio 挂 Foundry agent 要求主 agent 是 Microsoft Copilot harness（原 GitHub Copilot harness）、Foundry agent 开启 Activity 协议；Voice Live 接 agent 必须 Entra 认证，Prompt Agent 按 agent 绑定，Hosted Agent 经 Responses 或 Invocations 协议直连（2026-12-28 复核，原写"只认 Prompt Agent"）；数字人渲染只能来自 Azure Speech avatar；关闭公网的 Foundry project 不能从 portal 发布到 M365；managed app 只服务内部 Entra 用户。另有一票否决项：gpt-realtime 在 Global Standard 下可能在资源地域之外处理数据，严格驻留的客户要先过合规。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0aad0b22
- 2026-12-28 14:25｜/revalidate｜最近更新 2026-11-08→2026-12-28；复核 （无）→2026-12-28 修订——依据：Copilot-Managed-Runti…；新增证据 本人实测/支持、官方文档/支持；引文改写｜等级 待验证→已验证；置信度 0.5→0.9；状态 stale→active｜修订："managed app 同步调不到任何 harness"已被对照复测推翻，改为只有标准 harness 能被同步调用、要填占位 notificationUrl；其余硬约束本轮未核｜校验 60891443
- 2026-12-28 14:37｜人工（用户确认，Claude Code 执行）｜复核 2026-12-28 修订——依据：Copilot-Managed-Runti…→2026-12-28 修订——依据：Copilot-Managed-Runti…｜不变｜来源文章改名：系列 10 标题按 2026-12-28 复测改为《调用 Copilot Studio Agent 的误判与跑通》；证据项出处保留旧名（文章 frontmatter 加 aliases 解析）｜校验 f9d1ffb3
- 2026-12-28 17:06｜/revalidate｜论断 接缝处的硬约束比功能差异更决定成败——managed app 调 agent、…→接缝处的硬约束比功能差异更决定成败——managed app 调 agent、…；复核 2026-12-28 修订——依据：Copilot-Managed-Runti…→2026-12-28 修订——依据：[Use Voice Live with …；新增证据 官方文档/支持；引文改写｜不变｜修订：Voice Live 接 agent 不再只有一条路：Hosted Agent 的 Responses 与 Invocations 协议都能接；其余三处接缝仍各只有一条官方路｜校验 2b356861
