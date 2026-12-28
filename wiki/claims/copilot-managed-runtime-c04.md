---
title: "SDK 不直接发请求而是经宿主调 Connector——只在宿主里可用，宿主外调用既不返回也不报错；能在构建期算的不放运行期"
id: copilot-managed-runtime-c04
tags:
  - wiki
  - claim
---

### Claim: SDK 不直接发请求而是经宿主调 Connector——只在宿主里可用，宿主外调用既不返回也不报错；能在构建期算的不放运行期
- **ID**：copilot-managed-runtime-c04
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列04：SDK与数据接入]]、[[Copilot-Managed-Runtime系列07：零Connector的分析页面]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列04：SDK与数据接入]]｜步骤：npm run dev（宿主外）调用 SDK，既不返回也不报错
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列07：零Connector的分析页面]]
  - 官方文档｜2026-12-28｜支持｜[Copilot Managed Runtime architecture](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/architecture)｜SDK exposes APIs that your code uses and the generated models and services your app uses to perform data requests through connectors；宿主负责 Entra 认证、加载与运行时治理
  - 官方文档｜2026-12-28｜支持｜[Initialize partner apps in Copilot Managed Runtime](https://learn.microsoft.com/en-us/copilot/managed-runtime/partner-integration/initialize-app)｜SDK 包为 @microsoft/cmr-apps，按子路径导入 getContext（/app）、getUser（/auth）、getClient（/data）；CLI 包为 @microsoft/cmr-cli。getUser / getContext 字段个数与宿主外调用悬空本轮未重测
- **复核**：2026-12-28 确认——依据：[Copilot Managed Runtime architecture](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/architecture)、[Initialize partner apps in Copilot Managed Runtime](https://learn.microsoft.com/en-us/copilot/managed-runtime/partner-integration/initialize-app)

> `getUser` 只给三个字段，`getContext()` 只有 appId、environmentId、sessionId；DataClient 不抛异常要查 `success`；`ms app add data-source` 一条命令做三件事（在租户建连接、改 `ms.config.json`、生成强类型代码，两者都要入库）。本地用 `ms app dev` 接宿主，纯 Vite 下要降级。（2026-12-28 复核：SDK 包名现为 `@microsoft/cmr-apps`，CLI 包名从 `@microsoft/managed-apps-cli` 改为 `@microsoft/cmr-cli`，查新文档时按新名字找。）知识库应用的洞察、建议、统计、演进四页零 Connector：同步脚本一次写出五个静态 JSON，前端只做筛选聚合，建议页是以数据自身日期为基准的固定阈值纯函数规则——所有数字在 deploy 时固定，页面须标明生成时间与来源版本。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e2e7917f
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 35a4cf2f
- 2026-12-28 14:13｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Copilot Managed Runt…；新增证据 官方文档/支持、官方文档/支持；引文改写｜状态 stale→active｜确认：SDK 经宿主调 Connector、宿主负责认证与治理由官方架构与 CSP 文档确认；包名已改为 @microsoft/cmr-apps / @microsoft/cmr-cli；字段个数与宿主外悬空为 10-27 实测｜校验 bab356e3
