---
title: "环境是租户内的隔离容器——开发者环境不活动会先禁用再删除；环境所在区域会影响功能可用性，抢先体验区不适合放给别人用的 agent"
id: copilot-studio-c02
tags:
  - wiki
  - claim
---

### Claim: 环境是租户内的隔离容器——开发者环境不活动会先禁用再删除；环境所在区域会影响功能可用性，抢先体验区不适合放给别人用的 agent
- **ID**：copilot-studio-c02
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列01：产品全景与环境]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列01：产品全景与环境]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
  - 官方文档｜2026-12-28｜支持｜[Automatic deletion of Power Platform environments](https://learn.microsoft.com/en-us/power-platform/admin/automatic-environment-cleanup)｜After 30 days of inactivity, the system automatically disables environments. If, after 15 days, you don't re-enable the environment, the system deletes the environment. You have seven days to recover；managed environments 60 天；You can't turn off this cleanup mechanism
  - 官方文档｜2026-12-28｜支持｜[Power Apps preview program](https://learn.microsoft.com/en-us/power-apps/maker/powerapps-preview-program)｜Preview (United States) has been replaced with the Early release cycle option；[Early release cycle environments](https://learn.microsoft.com/en-us/power-platform/admin/early-release)：Early release cycle environments allow you to validate scenarios that matter to you before updates reach your business-critical apps
- **复核**：2026-12-28 修订——依据：[Automatic deletion of Power Platform environments](https://learn.microsoft.com/en-us/power-platform/admin/automatic-environment-cleanup)、[Power Apps preview program](https://learn.microsoft.com/en-us/power-apps/maker/powerapps-preview-program)

> 个人开发者环境不占容量、自己能建，但长期不活动会被禁用再删除（官方时间线：30 天不活动禁用，再过 15 天删除，删除后 7 天内可恢复；托管环境 60 天才禁用；这个机制关不掉）。区域实测：同一批上传文件，在 `unitedstatesfirstrelease`（抢先体验区，界面写 Preview (United States)，官方现在叫早期发布环境，用来在更新进入关键业务之前先验证、门户走 preview 子域名）的环境里一整晚都是 In progress、检索不到；新建 `unitedstates` 正式区域的开发者环境（BAP API 约 20 秒），单篇约 5 分钟可检索。打开 Dataverse search 不是解法。agent 可以和它服务的 app 放在不同环境、不同区域——人在 Teams 里直接用 agent，不经过 app。单租户单次对照，区域差异可能随时间消失。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 278bd593
- 2026-12-28 15:18｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Automatic deletion o…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：补清理时间线：开发者环境 30 天不活动禁用、再 15 天删除、删后 7 天可恢复（托管环境 60 天），机制关不掉；Preview (United States) 已改称早期发布环境｜校验 22fac82d
