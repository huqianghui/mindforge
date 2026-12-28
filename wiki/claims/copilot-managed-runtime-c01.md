---
title: "Managed Runtime 是企业内部交互应用的托管层——平台承担身份、分享与治理，代价是没有自有域名、后端只能靠 Connector、需额外许可"
id: copilot-managed-runtime-c01
tags:
  - wiki
  - claim
---

### Claim: Managed Runtime 是企业内部交互应用的托管层——平台承担身份、分享与治理，代价是没有自有域名、后端只能靠 Connector、需额外许可
- **ID**：copilot-managed-runtime-c01
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]
- **首次出现**：2026-10-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-26｜支持｜[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]
  - 官方文档｜2026-12-28｜支持｜[Copilot Managed Runtime licensing FAQ](https://learn.microsoft.com/en-us/copilot/managed-runtime/admin/apps/licensing-faq)｜运行应用需要 A Power Apps Premium license 或 Inclusion in a spending policy that includes Copilot Managed Runtime（每次 API 调用 0.1 Copilot Credit）；随 Microsoft 365 / Dynamics 365 附带的 Power Apps 使用权不覆盖 Managed Runtime 应用
  - 官方文档｜2026-12-28｜支持｜[What is Microsoft Copilot Managed Runtime](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/overview)｜Teams that use GitHub Enterprise Cloud can keep their source, reviews, and repository policies in GitHub；另 [Copilot Managed Runtime architecture](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/architecture)：仓库 can be platform-provisioned or an external GitHub repository。"没有自有域名"本轮未找到官方原话（运行地址固定为 play.managedapps.cloud.microsoft/apps/<app-id>）
- **复核**：2026-12-28 确认——依据：[Copilot Managed Runtime licensing FAQ](https://learn.microsoft.com/en-us/copilot/managed-runtime/admin/apps/licensing-faq)、[What is Microsoft Copilot Managed Runtime](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/overview)

> 选型分界：公开站点 → GitHub Pages / Static Web Apps；内容协作 → SharePoint；企业内部交互应用 → Managed Runtime；自有后端与容器 → App Service / Container Apps；复杂场景常是"Managed Runtime 前端 + Azure 后端"的组合。两个最容易踩的坑：有 M365 不等于能免费运行（需 Power Apps Premium 或 Managed Application Copilot Credits）；个人 GitHub 仓库不能直接绑定（只支持 GitHub Enterprise Cloud 组织仓库或平台托管仓库）。七维对比与决策树单篇来源，`internal-app-hosting-selection` 决策页未建（HOLD），表格留在原文。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f4f44e20
- 2026-12-28 14:13｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Copilot Managed Runt…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：许可要求（Power Apps Premium 或含 Managed Runtime 的支出策略，M365 附带的使用权不覆盖）与 GitHub Enterprise Cloud 绑定由官方文档确认｜校验 b49f4ee0
