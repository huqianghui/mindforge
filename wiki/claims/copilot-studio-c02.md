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
- **最近更新**：2026-10-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列01：产品全景与环境]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]

> 个人开发者环境不占容量、自己能建，但长期不活动会被禁用再删除。区域实测：同一批上传文件，在 `unitedstatesfirstrelease`（抢先体验区，界面写 Preview (United States)、门户走 preview 子域名）的环境里一整晚都是 In progress、检索不到；新建 `unitedstates` 正式区域的开发者环境（BAP API 约 20 秒），单篇约 5 分钟可检索。打开 Dataverse search 不是解法。agent 可以和它服务的 app 放在不同环境、不同区域——人在 Teams 里直接用 agent，不经过 app。单租户单次对照，区域差异可能随时间消失。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 278bd593
