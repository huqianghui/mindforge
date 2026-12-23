---
title: "SharePoint 和 Managed Runtime 不在同一层——SharePoint 既是内容平台，也是 Managed Runtime 的数据源；能加 SharePoint Connector 不等于用户能读任意站点"
id: copilot-managed-runtime-c12
tags:
  - wiki
  - claim
---

### Claim: SharePoint 和 Managed Runtime 不在同一层——SharePoint 既是内容平台，也是 Managed Runtime 的数据源；能加 SharePoint Connector 不等于用户能读任意站点
- **ID**：copilot-managed-runtime-c12
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]
- **首次出现**：2026-10-26
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-26｜支持｜[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]

> 作为内容平台，SharePoint 管文档库、新闻、部门门户、列表、搜索、简单页面和表单，是 Teams 与 Viva 的入口，但不能当任意 React、Three.js、WebGL 应用的运行时，复杂前端要 SPFx 或嵌入外部应用；作为 Managed Runtime 的数据源，它经 SharePoint Connector 提供站点、列表、文档，CLI 引导选连接、站点和列表并生成类型代码。连接身份要对目标站点有权限，Connector 也不能被 DLP 或 ACP 拦掉，所以 Connector 权限受连接身份、站点权限、DLP 与条件访问共同约束。职责划分：SharePoint 管内容、文件、列表与站点权限，Managed Runtime 管应用入口、登录、分享与 Connector 治理，Entra 管身份与条件访问，Azure 管复杂 API、计算、索引、数据库、容器和后台作业。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e8ccb2ed
