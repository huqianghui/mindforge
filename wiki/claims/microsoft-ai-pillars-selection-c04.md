---
title: "大脑控制权分三档——不自控走 Copilot Studio 或 Prompt Agent，要 skill 不想持有 harness 加 Copilot harness，要改 loop 才上 Hosted"
id: microsoft-ai-pillars-selection-c04
tags:
  - wiki
  - claim
---

### Claim: 大脑控制权分三档——不自控走 Copilot Studio 或 Prompt Agent，要 skill 不想持有 harness 加 Copilot harness，要改 loop 才上 Hosted
- **ID**：microsoft-ai-pillars-selection-c04
- **关于**：[[microsoft-ai-pillars-selection]]、[[agent-harness]]、[[copilot-studio]]
- **关于关系**：[[microsoft-ai-pillars-selection]] `uses` [[copilot-studio]]
- **来源**：[[foundry-agent-type-selection]]、[[Foundry-Agent与Copilot-Studio的选型]]
- **首次出现**：2026-11-08
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-08｜支持｜[[foundry-agent-type-selection]]
  - 推断｜2026-11-08｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 官方文档｜2026-12-28｜支持｜[Prompt agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)｜不自写编排用 Prompt Agent；可选 Microsoft Copilot harness（预览）；需自带框架、中间件、运行环境时改用 Hosted Agent
  - 官方文档｜2026-12-28｜支持｜[What is Microsoft Foundry Agent Service?](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)｜Prompt 最省事，Hosted 控制最多
  - 官方文档｜2026-12-28｜支持｜[Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)｜Copilot Studio 内重活用 Microsoft Copilot harness
- **复核**：2026-12-28 确认——依据：[Prompt agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)、[What is Microsoft Foundry Agent Service?](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)、[Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)

> 不需要自定义 planner、官方工具够用、治理是刚需 → Copilot Studio 的 harness 或 Foundry Prompt Agent；要 skills、托管执行、文件、子 agent 但不想自己持有 harness → Prompt Agent + Microsoft Copilot harness（公开预览）；出现长期记忆、显式状态机、复杂多 agent、审批节点、跨模型路由、自定义 planner 任一信号 → Hosted Agent。Copilot Studio 内部的重活（自主拆解、沙箱执行、读写 Office 文件）放 Microsoft Copilot harness（原 GitHub Copilot harness）。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 61a6c986
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-11-08→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Prompt agents in Fou…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Foundry 官方页面仍把 Prompt Agent、Prompt Agent 加 Microsoft Copilot harness（公开预览）、Hosted Agent 作三档，条件与正文一致；Copilot Studio 内重活放 Microsoft Copilot harness 也与官方一致。｜校验 8b02ba3b
