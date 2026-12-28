---
title: "发布依赖渠道、渠道依赖认证——Microsoft 认证下只剩 Teams、SharePoint、M365 Copilot 这类微软渠道；勾选\"在 M365 Copilot 中可用\"决定它能否在 M365 Copilot 里用（不勾只在 Teams 里），实测勾选后才有用来拼对话链接的 titleId"
id: copilot-studio-c05
tags:
  - wiki
  - claim
---

### Claim: 发布依赖渠道、渠道依赖认证——Microsoft 认证下只剩 Teams、SharePoint、M365 Copilot 这类微软渠道；勾选"在 M365 Copilot 中可用"决定它能否在 M365 Copilot 里用（不勾只在 Teams 里），实测勾选后才有用来拼对话链接的 titleId
- **ID**：copilot-studio-c05
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列06：Standard-Agent的配置与发布]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-28
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-28｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]｜步骤：系列 08 加渠道并发布（Channels 在 +2 菜单，发布约 40 秒后 publishedon 有值）
  - 推断｜2026-10-28｜支持｜[[Copilot-Studio系列06：Standard-Agent的配置与发布]]
  - 官方文档｜2026-12-28｜支持｜[Configure user authentication in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-end-user-authentication)｜Authenticate with Microsoft automatically sets up Microsoft Entra ID authentication for Teams, SharePoint, Power Apps, and Microsoft Copilot；If you need authentication on other channels, choose Authenticate manually
  - 官方文档｜2026-12-28｜支持｜[Connect and configure an agent for Teams and Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams)｜If you don't select Make agent available in Microsoft Copilot, your agent is only available in Teams；You must publish the agent at least once。不勾时有没有 titleId 未单独测
- **复核**：2026-12-28 修订——依据：[Configure user authentication in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-end-user-authentication)、[Connect and configure an agent for Teams and Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams)

> **原论断**：发布依赖渠道、渠道依赖认证——Microsoft 认证下只剩 M365 系渠道；勾选"在 M365 Copilot 中可用"后 agent 才有 titleId，人才能在 Teams 和 M365 Copilot 里直接用它
>
> **修订说明（2026-12-28 修订）**：原标题写"勾选后人才能在 Teams 和 M365 Copilot 里直接用"，读起来像 Teams 也要靠这个勾。官方文档写明不勾时 agent 只在 Teams 里可用，这个勾只决定 M365 Copilot。titleId 在勾选后出现是 10-28 的实测，不勾时有没有 titleId 没有单独测过。
>
> 以下为原记录：
>
> Publish 按钮在配置至少一个渠道之前是灰的。titleId（`T_…`）是第三套标识（显示名、schema name、bot GUID 之外），用途是拼"打开与该 agent 对话"的链接，不是程序调用的 id。以 Dataverse `bots.publishedon` 有值为准判断发布成功；界面可能卡在 "Turning on Teams…"（一次 6 分钟、另一次约 1 分钟）。新版门户 Channels 在顶部标签 "+2" 菜单里，`/channels` 路径是空白页。索引没完成也能发布，但发布后检索不到任何内容。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c439483a
- 2026-12-28 09:47｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 7ba58478
- 2026-12-28 15:18｜/revalidate｜论断 发布依赖渠道、渠道依赖认证——Microsoft 认证下只剩 M365 系渠道…→发布依赖渠道、渠道依赖认证——Microsoft 认证下只剩 Teams、Sh…；最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Configure user authe…；新增证据 官方文档/支持、官方文档/支持；引文改写｜状态 stale→active｜修订："在 M365 Copilot 中可用"只决定 M365 Copilot，不勾也能在 Teams 里用；Microsoft 认证覆盖 Teams、SharePoint、Power Apps、M365 Copilot｜校验 3f0c7c1e
