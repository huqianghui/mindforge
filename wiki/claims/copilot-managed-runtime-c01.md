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
- **最近更新**：2026-10-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-26｜支持｜[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]

> 选型分界：公开站点 → GitHub Pages / Static Web Apps；内容协作 → SharePoint；企业内部交互应用 → Managed Runtime；自有后端与容器 → App Service / Container Apps；复杂场景常是"Managed Runtime 前端 + Azure 后端"的组合。两个最容易踩的坑：有 M365 不等于能免费运行（需 Power Apps Premium 或 Managed Application Copilot Credits）；个人 GitHub 仓库不能直接绑定（只支持 GitHub Enterprise Cloud 组织仓库或平台托管仓库）。七维对比与决策树单篇来源，`internal-app-hosting-selection` 决策页未建（HOLD），表格留在原文。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f4f44e20
