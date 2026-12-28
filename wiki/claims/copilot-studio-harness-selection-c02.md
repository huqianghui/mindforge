---
title: "按任务重量选——简单任务用重 harness 会\"想太多\"，能用的 Standard 不必迁移；重活放 Microsoft Copilot harness（原 GitHub Copilot harness）在后台跑，经共享数据与前台 Standard 解耦"
id: copilot-studio-harness-selection-c02
tags:
  - wiki
  - claim
---

### Claim: 按任务重量选——简单任务用重 harness 会"想太多"，能用的 Standard 不必迁移；重活放 Microsoft Copilot harness（原 GitHub Copilot harness）在后台跑，经共享数据与前台 Standard 解耦
- **ID**：copilot-studio-harness-selection-c02
- **关于**：[[copilot-studio-harness-selection]]、[[agent-harness]]
- **关于关系**：[[copilot-studio-harness-selection]] `uses` [[agent-harness]]
- **来源**：[[Copilot-Studio系列03：四种Harness对比与选型]]、[[Copilot-Studio系列04：Agent、Workflow与App的协作]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列03：四种Harness对比与选型]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列04：Agent、Workflow与App的协作]]
  - 官方文档｜2026-10-27｜支持｜[Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)｜官方按任务重量从轻到重的选择原则
  - 官方文档｜2026-12-28｜支持｜[Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)｜Standard 适合定义明确、规则化、要可预测答案的场景；Microsoft Copilot harness 适合长任务、多工具、文件、端到端业务流程
  - 官方文档｜2026-12-28｜支持｜[How the Microsoft Copilot harness helps agents complete complex tasks](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/how-the-microsoft-copilot-harness-in-copilot-studio-helps-agents-finish-the-job)｜Standard 仍适合秒级响应的对话式 agent，Microsoft Copilot harness 面向更长更复杂的工作；原名 GitHub Copilot harness
  - 本人实测｜2026-12-28｜限定｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]｜步骤：在 managed app 里经 Copilot Studio Connector 的 ExecuteCopilotAsyncV2 调用，标准 harness 已发布 agent 填占位 notificationUrl 可同步返回；Microsoft Copilot harness 的 agent 该动作不支持，故前台 Standard 与后台重 harness 只能经共享数据、不能直接同步调用解耦
- **复核**：2026-12-28 确认——依据：[Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)、[How the Microsoft Copilot harness helps agents complete complex tasks](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/how-the-microsoft-copilot-harness-in-copilot-studio-helps-agents-finish-the-job)、[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]

> 官方判断原则是一条从轻到重的光谱：任务长度、执行路径能否提前写清、上下文有界还是大文件大数据、对可预测性的要求、延迟与费用承受度。迁移 = 重新架构（先定义任务、边界、评估标准，再把 topics / flows / 变量映射到 instructions、skills、tools、workflows、memory）。判断示例：企业内部"基于知识库文章带引用回答"→ Standard。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 16639f9d
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 d8c0cc43
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Harnesses in Copilot…；新增证据 官方文档/支持、官方文档/支持、本人实测/限定｜状态 stale→active｜确认：官方当前页仍按"任务复杂度"给出选择原则，Standard 适合规则明确、可预测的场景，Microsoft Copilot harness 适合长任务、多工具、文件处理，改名也属实；"想太多""后台经共享数据解耦"是作者判断，官方页面没有这两句，但库内实测的连接器限制与之相容。｜校验 4615bb49
