---
title: "只给本应用用的个人数据放 App state，要与 agent 或流程共享才用 Dataverse——App state 默认全员共享，必须手改 schema 加 perUser"
id: copilot-managed-runtime-c06
tags:
  - wiki
  - claim
---

### Claim: 只给本应用用的个人数据放 App state，要与 agent 或流程共享才用 Dataverse——App state 默认全员共享，必须手改 schema 加 perUser
- **ID**：copilot-managed-runtime-c06
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列08：用App-state保存用户数据]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列08：用App-state保存用户数据]]｜步骤：ms app add data-source 输出"Skipped 22 of 45 actions"，SDK 通用写入返回 404；App state 未加 perUser 时跨用户可见
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
  - 实践｜2026-12-28｜支持｜[[Copilot-Managed-Runtime系列08：用App-state保存用户数据]]｜实践记录 2026-12-28：知识库 managed app 的阅读进度与收藏仍存 App state，集合声明 x-ms-ownership: perUser，平台按登录身份隔离；官方文档未找到 App state 页面（实验性接口）
- **复核**：2026-12-28 确认——依据：[[Copilot-Managed-Runtime系列08：用App-state保存用户数据]]（实践；官方无文档）

> Dataverse 原计划被租户 DLP 挡住：`ms app add data-source` 跳过全部写入动作，SDK 通用写入返回 404。App state 是实验性同源接口，不经 Connector、不受 DLP，按用户隔离由平台强制，但不加 `x-ms-ownership: perUser` 就是全员共享（A 的进度会被 B 覆盖）；本地 dev 不提供接口只能部署后验证；PUT 是整条覆盖，前端本机先写、云端去抖写。连带后果：App state 写得进去但触发不了 workflow，能触发 workflow 的 Dataverse 又写不进去——"应用写表、workflow 调 agent"的异步方案卡在存储上。不要手工把被屏蔽的动作补回数据源描述（等于绕过 DLP）。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4e0af1c3
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 9a78f457
- 2026-12-28 14:13｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：Copilot-Managed-Runti…；新增证据 实践/支持｜状态 stale→active｜确认：官方无 App state 文档可核；知识库 managed app 至今仍用 App state 加 x-ms-ownership: perUser 保存阅读进度与收藏，作为持续实践证据｜校验 0cf430f8
