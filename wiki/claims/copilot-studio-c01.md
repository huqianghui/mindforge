---
title: "Power Platform 是地基和管理平面，Copilot Studio 是盖在上面的一个产品——agent、workflow、app 共享地基，不共享运行时"
id: copilot-studio-c01
tags:
  - wiki
  - claim
---

### Claim: Power Platform 是地基和管理平面，Copilot Studio 是盖在上面的一个产品——agent、workflow、app 共享地基，不共享运行时
- **ID**：copilot-studio-c01
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列01：产品全景与环境]]、[[Copilot-Studio系列04：Agent、Workflow与App的协作]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列01：产品全景与环境]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列04：Agent、Workflow与App的协作]]
  - 官方文档｜2026-12-28｜支持｜[Add Power Platform connectors as knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-real-time-connectors)｜These connections are established in Power Platform, and the same connection is used with Copilot Studio. Since the same connections are used, customers govern and manage the use of the knowledge source and actions through the same data policies
  - 官方文档｜2026-12-28｜支持｜[Automatic deletion of Power Platform environments](https://learn.microsoft.com/en-us/power-platform/admin/automatic-environment-cleanup)｜The measure accounts for all activity by users, makers, and admins across Power Apps, Power Automate, Power Platform, Microsoft Copilot Studio, and Dataverse。"app 没有直接触发 workflow 的入口"本轮未核
- **复核**：2026-12-28 确认——依据：[Add Power Platform connectors as knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-real-time-connectors)、[Automatic deletion of Power Platform environments](https://learn.microsoft.com/en-us/power-platform/admin/automatic-environment-cleanup)

> 环境、Dataverse、Connector、DLP、Solutions 属于地基，所以 Copilot Studio、Power Apps、Power Automate 共用同一套 Connector 目录和数据策略。三类构建物像 Power Virtual Agents、Power Automate 流程、Power Apps 应用的新版，但运行时是新的。一个 managed app 的管理横跨两个 admin center：清单、使用量、Credits 在 M365 一侧，环境、连接、DLP 在 Power Platform 一侧。三者之间最主要的协作方式不是互相调用，而是**共享同一份数据**（后台 workflow 与 agent 写进 Dataverse/SharePoint，app 读出来让人决定，决定写回再触发下一步）；app 没有直接触发 workflow 的入口，靠改数据触发（这一点 2026-12-28 复核时没有单独核）。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0996b1bb
- 2026-12-28 15:18｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Add Power Platform c…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方文档写明连接建在 Power Platform、Copilot Studio 用同一个连接、受同一套数据策略管；环境活跃度把 Copilot Studio 与 Power Apps / Automate / Dataverse 合算｜校验 fbafc25a
