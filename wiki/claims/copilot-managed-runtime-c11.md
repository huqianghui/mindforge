---
title: "创作入口再多，产物都是同一种静态 SPA、跑在同一个宿主里——Copilot Studio 生成的应用和手写的 React 应用在能力和限制上没有本质差别；\"看起来像静态网站\"是因为托管的确实是静态资源，只是前面多了一层身份与治理壳"
id: copilot-managed-runtime-c11
tags:
  - wiki
  - claim
---

### Claim: 创作入口再多，产物都是同一种静态 SPA、跑在同一个宿主里——Copilot Studio 生成的应用和手写的 React 应用在能力和限制上没有本质差别；"看起来像静态网站"是因为托管的确实是静态资源，只是前面多了一层身份与治理壳
- **ID**：copilot-managed-runtime-c11
- **关于**：[[copilot-managed-runtime]]、[[copilot-studio]]
- **关于关系**：[[copilot-studio]] `uses` [[copilot-managed-runtime]]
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
  - 官方文档｜2026-12-28｜支持｜[What is Microsoft Copilot Managed Runtime](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/overview)｜原句：All four paths produce the same kind of artifact: an app that runs in Copilot Managed Runtime, inherits your tenant's default governance policy (approved connectors, sharing rules, content security policy), and shows up in the admin inventory；角色表：用户 / Cowork 与 Copilot Code / Copilot Studio / CLI 与 SDK / M365 管理中心
  - 官方文档｜2026-12-28｜支持｜[Copilot Managed Runtime architecture](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/architecture)｜A TypeScript or JavaScript single-page application (SPA) is a prerequisite
- **复核**：2026-12-28 确认——依据：[What is Microsoft Copilot Managed Runtime](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/overview)、[Copilot Managed Runtime architecture](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/architecture)

> 运行中的应用拆成三块：作者的 TypeScript / JavaScript SPA（前提条件，不支持服务端渲染和任意后端）、平台提供的 SDK（暴露宿主 API，添加 Connector 时生成类型和服务代码）、平台负责的宿主（Entra 认证、加载应用、条件访问、DLP、分享限制）。入口按角色分：最终用户在 managedapps 门户打开有权限的应用，maker 在 Copilot Studio 用自然语言生成，业务用户在 Cowork 或 Code 对话里让 coding agent 生成，专业开发者用 CLI 加 SDK，管理员在 M365 管理中心看清单与健康。拆开一个已上线的分析看板：两层 iframe，内层是约 2 MB 的 ES module 加一个 CSS bundle，典型的 Vite 打包 React 应用，bundle 里能看到应用自选的图表与路由库；部分指标文本直接出现在 bundle 里，说明至少一部分数据是随发布携带的快照，只在重新部署后更新——要实时数据就走 Connector 并在页面上标明数据时间。同类看板完全能复现，难点不在托管，而在指标语义、数据准备和页面设计。另外，Preview 地址每次 build 更新、只给有仓库写权限的开发者看，Live 地址只在 deploy 时更新、是固定快照；分享分 play 与 edit 两级、互相独立。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 79259bc1
- 2026-12-28 14:13｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 确认——依据：[What is Microsoft Co…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方概览写明四条创作入口产出同一种应用、继承同一套治理，SPA 是前提；角色与入口和正文一致｜校验 32471fe9
