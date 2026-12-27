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
- **最近更新**：2026-10-29
- **最近核实**：2026-10-27
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列04：SDK与数据接入]]｜步骤：npm run dev（宿主外）调用 SDK，既不返回也不报错
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列07：零Connector的分析页面]]

> `getUser` 只给三个字段，`getContext()` 只有 appId、environmentId、sessionId；DataClient 不抛异常要查 `success`；`ms app add data-source` 一条命令做三件事（在租户建连接、改 `ms.config.json`、生成强类型代码，两者都要入库）。本地用 `ms app dev` 接宿主，纯 Vite 下要降级。知识库应用的洞察、建议、统计、演进四页零 Connector：同步脚本一次写出五个静态 JSON，前端只做筛选聚合，建议页是以数据自身日期为基准的固定阈值纯函数规则——所有数字在 deploy 时固定，页面须标明生成时间与来源版本。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e2e7917f
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 35a4cf2f
