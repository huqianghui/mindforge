---
title: "外层地址里的 hash 和查询串传不进宿主新建的 iframe——深链只能打开应用首页，改应用代码也绕不过去"
id: copilot-managed-runtime-c10
tags:
  - wiki
  - claim
---

### Claim: 外层地址里的 hash 和查询串传不进宿主新建的 iframe——深链只能打开应用首页，改应用代码也绕不过去
- **ID**：copilot-managed-runtime-c10
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列13：静态内容缓存与深链限制]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-29
- **最近更新**：2026-12-29
- **最近核实**：2026-10-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-29｜支持｜[[Copilot-Managed-Runtime系列13：静态内容缓存与深链限制]]｜步骤：带 hash 的深链打开总是首页；getContext() 只给 appId、environmentId、sessionId
  - 推断｜2026-10-29｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **复核**：2026-12-29 待定——依据：[Partner Integration Architecture](https://learn.microsoft.com/en-us/copilot/managed-runtime/partner-integration/architecture)（应用在宿主的沙箱 iframe 里运行，不能假定自己是顶层窗口，只是旁证）；线索：[microsoft/Copilot-Managed-Runtime#17 深链功能请求](https://github.com/microsoft/Copilot-Managed-Runtime/issues/17) 仍 open，贡献者 2026-11-11 回复 deep linking 计划 2027 年初支持——到时须重查，可能转为退役或含义修订

> `…/apps/<app>/#/doc/<路径>` 与 `?doc=<路径>` 两种都打开首页：加载器 iframe 的 src 只有 `…/_platform/app/loader?ms_embedderOrigin=…`，应用读到的 `location.hash` 为空，`getContext()` 也不带外层参数；应用在跨域子 iframe 里读不到父页面地址——这是隔离设计的一部分。应用内跳转不受影响（改的是应用自己 iframe 的 hash）。后果：对外链接（邮件、Teams、agent 回答的"来源"）一律指向公开原文；"分享应用里的某一页"做不到；需要可分享单页链接的场景，静态站或 SharePoint 更合适。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0b6e7431
- 2026-12-29 22:40｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 2b63b23c
- 2026-12-29 22:42｜Loop⑥｜最近更新 2026-10-29→2026-12-29；复核 （无）→2026-12-29 待定——依据：[Partner Integration …｜不变｜待定：官方文档未涉及该论断核心，记一次复核尝试｜校验 1662769a
