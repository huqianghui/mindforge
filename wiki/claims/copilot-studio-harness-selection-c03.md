---
title: "\"能否被应用同步调用\"又是区分 harness 的一维——标准 harness 经 Copilot Studio Connector 的 ExecuteCopilotAsyncV2 能同步拿回答（占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用；10-28 的\"对所有 harness 都是否\"是漏填参数的误判"
id: copilot-studio-harness-selection-c03
tags:
  - wiki
  - claim
---

### Claim: "能否被应用同步调用"又是区分 harness 的一维——标准 harness 经 Copilot Studio Connector 的 ExecuteCopilotAsyncV2 能同步拿回答（占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用；10-28 的"对所有 harness 都是否"是漏填参数的误判
- **ID**：copilot-studio-harness-selection-c03
- **关于**：[[copilot-studio-harness-selection]]、[[agent-harness]]
- **关于关系**：[[copilot-studio-harness-selection]] `uses` [[agent-harness]]
- **来源**：[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]、[[Copilot-Studio系列07：如何确认是Agent在回答]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
- **首次出现**：2026-10-28
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜失效：当时未带 notificationUrl（返回 400 后按 schema 推断为回调式），2026-12-28 对照复测推翻；原说明：n=4（四种 harness 各实测一次同步调用）
  - 推断｜2026-10-28｜支持｜[[Copilot-Studio系列07：如何确认是Agent在回答]]
  - 推断｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
  - 本人实测｜2026-12-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜n=3 对照：一次性测试应用经 ms app dev 接宿主，ExecuteCopilotAsyncV2('mf_MindforgeAsk', body) 带占位 notificationUrl 两次都同步返回 agent 按指令的回答（17.2 s / 5.8 s，completed 均为 false），不带 notificationUrl 的对照返回 400 Invalid request body——10-27 的"走不通"是漏填这一参数
  - 官方文档｜2026-12-28｜支持｜[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)｜原句：This action returns agent responses synchronously；notificationUrl：Placeholder URL ... The API requires this URL but doesn't use it in synchronous mode；前提是已发布的 agent
  - 官方文档｜2026-12-28｜支持｜[Call Microsoft Copilot Studio agents from Power Automate](https://learn.microsoft.com/en-us/power-automate/call-copilot-studio-agent)｜Copilot Studio connector 只支持标准 harness，原句：doesn't support agents powered by the Microsoft Copilot harness
- **复核**：2026-12-28 修订——依据：[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]（2026-12-28 对照复测）、[How to: Connect to Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)

> **原论断**："能否被应用同步调用"对所有 harness 都是否（2026-10 实测四种）——这一维不再区分选项，只决定集成方式（workflow 异步中转，或让人直接用 agent）
>
> **修订说明（2026-12-28 修订）**：CS03 最初判"要被应用程序化调用只能选 Standard"其实是对的。10-28 的复测把它推翻，是因为调用 ExecuteCopilotAsyncV2 时没带 notificationUrl，得到 400 后误判为回调式。2026-12-28 带占位值对照复测，标准 harness 同步返回回答。选型维度因此回到"任务重量 / 计费 / 运行时 / 能否被应用同步调用"四项。
>
> 以下为原记录：
>
> 最初 CS03 判为"要被应用程序化调用只能选 Standard"，10-28 复测推翻：Standard 的 Connector 动作要求回调地址、草稿 agent 被 CORS 拦下；Standard 与 Copilot Chat 发布后经 Work IQ 传 `agentId` 都被忽略；GitHub Copilot harness 三层堵死；Customer Conversation 渠道被 CSP 挡住（推断）。所以选型维度稳定为"任务重量 / 计费 / 运行时"三项，调用入口降为集成约束。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 736f6d89
- 2026-12-28 09:47｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 420a8cbd
- 2026-12-28 14:25｜/revalidate｜论断 "能否被应用同步调用"对所有 harness 都是否（2026-10 实测四种…→"能否被应用同步调用"又是区分 harness 的一维——标准 harness…；最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：Copilot-Managed-Runti…；新增证据 本人实测/支持、官方文档/支持、官方文档/支持；证据说明改动 本人实测 2026-10-28（标失效）；引文改写｜状态 stale→active｜修订：对照复测：标准 harness 能被应用同步调用，Microsoft Copilot harness 不能，"对所有 harness 都是否"是漏填参数的误判，这一维重新区分选项｜校验 c04a1ff2
- 2026-12-28 14:37｜人工（用户确认，Claude Code 执行）｜来源 Copilot-Managed-Runtime系列10：调用Copilot-S…→Copilot-Managed-Runtime系列10：调用Copilot-S…；复核 2026-12-28 修订——依据：Copilot-Managed-Runti…→2026-12-28 修订——依据：Copilot-Managed-Runti…｜不变｜来源文章改名：系列 10 标题按 2026-12-28 复测改为《调用 Copilot Studio Agent 的误判与跑通》；证据项出处保留旧名（文章 frontmatter 加 aliases 解析）｜校验 a788e0e1
