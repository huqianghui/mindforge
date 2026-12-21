---
title: "2026 年 Foundry 的路线是\"先把运行时做完、编排下沉到代码、再开放托管 harness\"——Copilot harness 进入 Foundry 后多了\"Microsoft 跑 loop、你只声明\"的第三种做法"
id: foundry-agent-service-c03
tags:
  - wiki
  - claim
---

### Claim: 2026 年 Foundry 的路线是"先把运行时做完、编排下沉到代码、再开放托管 harness"——Copilot harness 进入 Foundry 后多了"Microsoft 跑 loop、你只声明"的第三种做法
- **ID**：foundry-agent-service-c03
- **关于**：[[foundry-agent-service]]、[[agent-harness]]
- **关于关系**：[[foundry-agent-service]] `uses` [[agent-harness]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active

> 时间线：2026-03 Agent Service GA（带私网、Voice Live 与评测）；6 月 Toolboxes、Memory 进 Preview，发布到 Teams / M365 Copilot；7–8 月 Hosted Agent、Voice Live 集成、Toolboxes GA；Workflows 定于 2026-12-01 退役，托管的可视化编排这条路 Foundry 不走了。10 月底 Microsoft Copilot harness in Foundry 公开预览：agent 定义里 `harness.type` 设为 `microsoft_copilot_preview`，Microsoft 运行 agent loop 和沙箱，开发者声明式提供 skills、工具和指令，可用 azd 部署、定义与代码同进版本库——介于 Prompt Agent（全托管、黑盒 planner）和 Hosted Agent（自带框架）之间，用的是 GitHub Copilot / Copilot Studio 同一套 harness。
