---
title: "每接一个 Connector 过七关——白名单、返回类型、连接参数、allowedActions、首次授权、宿主外悬空、部署超时；其中两关\"状态正常但其实不通\""
id: copilot-managed-runtime-c07
tags:
  - wiki
  - claim
---

### Claim: 每接一个 Connector 过七关——白名单、返回类型、连接参数、allowedActions、首次授权、宿主外悬空、部署超时；其中两关"状态正常但其实不通"
- **ID**：copilot-managed-runtime-c07
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]、[[Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型]]
- **首次出现**：2026-10-28
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]｜步骤：系列 12 逐个接入 Connector 时记录（含 AADSTS50011、部署超时）
  - 推断｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型]]
  - 官方文档｜2026-12-28｜支持｜[Use shared connections in an app](https://learn.microsoft.com/en-us/copilot/managed-runtime/developer/apps/shared-connections)｜原句：This list is required for a shared connection ... If you don't set the allowed actions, users can't use the connection；Run the app locally with ms app dev ... Deployment checks that your shared connections have allowed actions configured
- **复核**：2026-12-28 确认——依据：[Use shared connections in an app](https://learn.microsoft.com/en-us/copilot/managed-runtime/developer/apps/shared-connections)

> "状态正常但不通"的两关：Azure OpenAI 资源名填成完整网址时连接仍显示 Connected、调用一直 502；共享连接部署时平台强制要求 `allowedActions`，而 `ms app dev` 不查这项、本地能跑不代表能部署。其余：留意 "Skipped N of M actions due to your organization's connector policy"；生成的返回类型可能是 `void`/`any`，先在宿主里打印一次；首次授权的等待会算进计时；宿主外 SDK 调用悬空需超时判断。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0d2496b8
- 2026-12-28 09:47｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 a54608dc
- 2026-12-28 14:13｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Use shared connectio…；新增证据 官方文档/支持｜状态 stale→active｜确认：共享连接必须配 allowedActions、由部署时检查，官方文档与"本地能跑不代表能部署"一致｜校验 65f5e063
