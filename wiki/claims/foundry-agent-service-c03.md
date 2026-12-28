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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-10-27｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]
  - 官方文档｜2026-10-27｜旁证｜[Microsoft Copilot harness in Foundry](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/)｜只支撑"托管 harness 进入 Foundry"一点
  - 官方文档｜2026-12-28｜支持｜[Introducing the Microsoft Copilot harness in Foundry Agent Service](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/)｜公开预览；harness.type 为 microsoft_copilot_preview；Microsoft 运行 agent loop 与沙箱；2026-12-01 起计费
  - 官方文档｜2026-12-28｜支持｜[GPT-5.6 now available in Microsoft Foundry（Azure 博客）](https://azure.microsoft.com/en-us/blog/frontier-models-and-production-agents-advancing-microsoft-foundry-for-the-agentic-era)｜Hosted agents 与 Toolboxes GA；Memory 与 routines 公开预览
  - 官方文档｜2026-12-28｜限定｜[Microsoft Foundry Blog](https://devblogs.microsoft.com/foundry)｜Hosted agents 可部署到自有 AKS 集群（公开预览）
- **复核**：2026-12-28 修订——依据：[Introducing the Microsoft Copilot harness in Foundry Agent Service](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/)、[GPT-5.6 now available in Microsoft Foundry（Azure 博客）](https://azure.microsoft.com/en-us/blog/frontier-models-and-production-agents-advancing-microsoft-foundry-for-the-agentic-era)、[Microsoft Foundry Blog](https://devblogs.microsoft.com/foundry)

> 时间线：2026-03 Agent Service GA（带私网、Voice Live 与评测）；6 月 Toolboxes、Memory 进 Preview，发布到 Teams / M365 Copilot；7 月 Hosted Agent（含 Hosted Agent 接 Voice Live）、Toolboxes GA，Memory 与 routines 仍为公开预览；Workflows 定于 2026-12-01 退役，托管的可视化编排这条路 Foundry 不走了。10 月底 Microsoft Copilot harness in Foundry 公开预览：agent 定义里 `harness.type` 设为 `microsoft_copilot_preview`，Microsoft 运行 agent loop 和沙箱，开发者声明式提供 skills、工具和指令，可用 azd 部署、定义与代码同进版本库——它仍是 prompt agent 上的一个选项（创建时选定，预览期不能事后切换），介于默认 Prompt Agent 和 Hosted Agent（自带框架）之间，Microsoft 官方称之为统一 harness 策略的一部分；2026-12-01 起按沙箱 vCPU 与内存计费。此外 Hosted Agent 的长任务恢复已 GA，并可在自有 AKS 集群上运行（预览）。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、官方文档/旁证｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2fea4c30
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 60016d10
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-11-07→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Introducing the Micr…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：路线判断被官方后续动作印证（Hosted Agent 与 Toolboxes GA、Workflows 退役、Copilot harness 公开预览），harness.type 与 azd 的写法逐字核到；需补细节：harness 仍是 prompt agent 的一个选项、预览期限制、2026-12-01 起计费、长任务恢复 GA、Hosted Agent 现可跑在自有 AKS（预览）；时间线具体日期只核到月份。｜校验 9d888eb2
