---
title: "在 managed app 里调 AI 只能经 Connector——Work IQ Copilot MCP、Azure OpenAI Connector、Copilot Studio Connector 都走得通（标准 harness 的已发布 agent 用 ExecuteCopilotAsyncV2，notificationUrl 填占位值即可同步拿到回答）；回答只有纯文本，引用靠提示词约定输出协议"
id: copilot-managed-runtime-c05
tags:
  - wiki
  - claim
---

### Claim: 在 managed app 里调 AI 只能经 Connector——Work IQ Copilot MCP、Azure OpenAI Connector、Copilot Studio Connector 都走得通（标准 harness 的已发布 agent 用 ExecuteCopilotAsyncV2，notificationUrl 填占位值即可同步拿到回答）；回答只有纯文本，引用靠提示词约定输出协议
- **ID**：copilot-managed-runtime-c05
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]、[[Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答]]、[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]、[[Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]｜失效：当时未带 notificationUrl（返回 400 后按 schema 推断为回调式），2026-12-28 对照复测推翻；原说明：n=3（三条路线各实测：Copilot Studio agent 不通，Work IQ 与 Azure OpenAI Connector 通）
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
  - 本人实测｜2026-12-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜n=3 对照：一次性测试应用经 ms app dev 接宿主，ExecuteCopilotAsyncV2('mf_MindforgeAsk', body) 带占位 notificationUrl 两次都同步返回 agent 按指令的回答（17.2 s / 5.8 s，completed 均为 false），不带 notificationUrl 的对照返回 400 Invalid request body——10-27 的"走不通"是漏填这一参数
  - 官方文档｜2026-12-28｜支持｜[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)｜原句：This action returns agent responses synchronously；notificationUrl：Placeholder URL ... The API requires this URL but doesn't use it in synchronous mode；前提是已发布的 agent
- **复核**：2026-12-28 修订——依据：[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]（2026-12-28 对照复测）、[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)

> **原论断**：在 managed app 里调 AI 只能经 Connector——Work IQ Copilot MCP 与 Azure OpenAI Connector 走得通，Copilot Studio agent 走不通；回答只有纯文本，引用靠提示词约定输出协议
>
> **修订说明（2026-12-28 修订）**：10-27 判"Copilot Studio agent 走不通"，是因为调用时 body 没带 notificationUrl，得到 400 后按 schema（只定义 201、标注为回调字段）推断它是回调式。2026-12-28 按官方 code apps 文档填占位值复测，两次都同步返回回答，不带的对照仍是 400。判断有没有拿到回答要看 responses，completed 两次都是 false，不能只看它。Microsoft Copilot harness 的 agent 官方不支持经这个 Connector 调用。
>
> 以下为原记录：
>
> 检索在浏览器里做（英文词 + 中文二元组、idf × 字段权重），提示词约定 SOURCES + 行内 `[n]` + `RELATED:` 行由应用解析。Work IQ：以用户身份调 M365 Copilot，回答要剥六层包装，首次授权约 74 秒、之后 15~20 秒，要求每人有 Copilot 许可证，提示词里的网址会被抽成 grounding 文件（要去掉）。Azure OpenAI：只能用 API Key 共享连接（Entra 连接报 AADSTS50011），部署名是每次调用的参数，同问题 4.6 秒、快 3~5 倍，成为默认后端。Copilot Studio agent：Connector 的 `ExecuteCopilotAsyncV2` 带占位 `notificationUrl` 可同步调标准 harness 的已发布 agent（2026-12-28 复测，原写"回调式、四种 harness 都调不到"）；Work IQ `agentId` 仍被忽略（详见 [[copilot-studio]]）。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a8aa5d4f
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 c94024f4
- 2026-12-28 14:25｜/revalidate｜论断 在 managed app 里调 AI 只能经 Connector——Work…→在 managed app 里调 AI 只能经 Connector——Work…；最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：Copilot-Managed-Runti…；新增证据 本人实测/支持、官方文档/支持；证据说明改动 本人实测 2026-10-27（标失效）；引文改写｜状态 stale→active｜修订：对照复测：Copilot Studio Connector 的 ExecuteCopilotAsyncV2 带占位 notificationUrl 能同步拿到标准 harness agent 的回答；10-27 的"走不通"是漏填参数｜校验 c3ad0a86
- 2026-12-28 14:37｜人工（用户确认，Claude Code 执行）｜来源 Copilot-Managed-Runtime系列05：在应用里调用AI的几条…→Copilot-Managed-Runtime系列05：在应用里调用AI的几条…；复核 2026-12-28 修订——依据：Copilot-Managed-Runti…→2026-12-28 修订——依据：Copilot-Managed-Runti…｜不变｜来源文章改名：系列 10 标题按 2026-12-28 复测改为《调用 Copilot Studio Agent 的误判与跑通》；证据项出处保留旧名（文章 frontmatter 加 aliases 解析）｜校验 5bf6a868
