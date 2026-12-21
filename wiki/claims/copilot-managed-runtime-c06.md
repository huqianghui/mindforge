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
- **最近更新**：2026-10-29
- **置信度**：0.75
- **状态**：active

> Dataverse 原计划被租户 DLP 挡住：`ms app add data-source` 跳过全部写入动作，SDK 通用写入返回 404。App state 是实验性同源接口，不经 Connector、不受 DLP，按用户隔离由平台强制，但不加 `x-ms-ownership: perUser` 就是全员共享（A 的进度会被 B 覆盖）；本地 dev 不提供接口只能部署后验证；PUT 是整条覆盖，前端本机先写、云端去抖写。连带后果：App state 写得进去但触发不了 workflow，能触发 workflow 的 Dataverse 又写不进去——"应用写表、workflow 调 agent"的异步方案卡在存储上。不要手工把被屏蔽的动作补回数据源描述（等于绕过 DLP）。
