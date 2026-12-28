---
title: "浏览器里的 managed app 能同步调标准 harness 的已发布 agent（ExecuteCopilotAsyncV2 + 占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用、Copilot Chat 未测；反方向——人在 Teams / M365 Copilot 里直接问 agent——仍是常规用法"
id: copilot-studio-c06
tags:
  - wiki
  - claim
---

### Claim: 浏览器里的 managed app 能同步调标准 harness 的已发布 agent（ExecuteCopilotAsyncV2 + 占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用、Copilot Chat 未测；反方向——人在 Teams / M365 Copilot 里直接问 agent——仍是常规用法
- **ID**：copilot-studio-c06
- **关于**：[[copilot-studio]]、[[agent-harness]]、[[copilot-managed-runtime]]
- **关于关系**：[[copilot-studio]] `uses` [[copilot-managed-runtime]]
- **来源**：[[Copilot-Studio系列03：四种Harness对比与选型]]、[[Copilot-Studio系列06：Standard-Agent的配置与发布]]、[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜失效：当时未带 notificationUrl（返回 400 后按 schema 推断为回调式），2026-12-28 对照复测推翻；原说明：n=4（四种 harness 均无法从 managed app 同步调用）
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列03：四种Harness对比与选型]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列06：Standard-Agent的配置与发布]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
  - 本人实测｜2026-12-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜n=3 对照：一次性测试应用经 ms app dev 接宿主，ExecuteCopilotAsyncV2('mf_MindforgeAsk', body) 带占位 notificationUrl 两次都同步返回 agent 按指令的回答（17.2 s / 5.8 s，completed 均为 false），不带 notificationUrl 的对照返回 400 Invalid request body——10-27 的"走不通"是漏填这一参数
  - 官方文档｜2026-12-28｜支持｜[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)｜原句：This action returns agent responses synchronously；notificationUrl：Placeholder URL ... The API requires this URL but doesn't use it in synchronous mode；前提是已发布的 agent
  - 官方文档｜2026-12-28｜支持｜[Call Microsoft Copilot Studio agents from Power Automate](https://learn.microsoft.com/en-us/power-automate/call-copilot-studio-agent)｜Copilot Studio connector 只支持标准 harness，原句：doesn't support agents powered by the Microsoft Copilot harness
- **复核**：2026-12-28 修订——依据：[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]（2026-12-28 对照复测）、[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)

> **原论断**：浏览器里的 managed app 同步调不到任何 harness 的 agent；反方向——人在 Teams / M365 Copilot 里直接问 agent——是常规用法且不受 app 限制
>
> **修订说明（2026-12-28 修订）**：原论断依据 10-27 实测：不带 notificationUrl 调用得到 400，按 schema 推断为回调式。2026-12-28 对照复测：带占位值后同步返回回答，不带仍是 400。Microsoft Copilot harness 的 agent，官方 Power Automate 文档写明 Copilot Studio connector 不支持；Copilot Chat（声明式）本轮未测。"唯一剩下的程序化路径是 workflow 异步中转"随之不成立，workflow 中转仍是 Microsoft Copilot harness 的路。
>
> 以下为原记录：
>
> Copilot Studio Connector 的 `ExecuteCopilotAsyncV2` 是回调式（必填 `notificationUrl`，给 Power Automate 设计），草稿 agent 被重定向到门户、被 CORS 拦下而 SDK 仍报 success；Work IQ `copilot_chat` 的 `agentId` 收下并回显但不生效。Microsoft Copilot harness（原 GitHub Copilot harness）在 Connector、协议（只回流式）、应用三层都被堵住。唯一剩下的程序化路径是经 workflow 异步中转。反过来，把同一批文章做成 Standard 知识库 agent 发布到 Teams，用户直接对话，不经过 app 的 CSP 与 Connector——同一份内容于是有 app（浏览、可视化、个人数据）与 agent（聊天里问答）两个出口。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 14303626
- 2026-12-28 14:25｜/revalidate｜论断 浏览器里的 managed app 同步调不到任何 harness 的 age…→浏览器里的 managed app 能同步调标准 harness 的已发布 a…；最近更新 2026-12-21→2026-12-28；复核 2026-12-21 修订（命名残留）——harness 名称按官方现行口径补…→2026-12-28 修订——依据：Copilot-Managed-Runti…；新增证据 本人实测/支持、官方文档/支持、官方文档/支持；证据说明改动 本人实测 2026-10-27（标失效）；引文改写｜不变｜修订：对照复测推翻"同步调不到任何 harness"：标准 harness 的已发布 agent 可经 ExecuteCopilotAsyncV2 加占位 notificationUrl 同步调用；Microsoft Copilot harness 官方不支持 Connector｜校验 76d5cebd
- 2026-12-28 14:37｜人工（用户确认，Claude Code 执行）｜来源 Copilot-Studio系列03：四种Harness对比与选型、Copil…→Copilot-Studio系列03：四种Harness对比与选型、Copil…；复核 2026-12-28 修订——依据：Copilot-Managed-Runti…→2026-12-28 修订——依据：Copilot-Managed-Runti…｜不变｜来源文章改名：系列 10 标题按 2026-12-28 复测改为《调用 Copilot Studio Agent 的误判与跑通》；证据项出处保留旧名（文章 frontmatter 加 aliases 解析）｜校验 95d2706a
