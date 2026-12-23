---
title: "选型主线唯一——是否需要自己控制 Agent Runtime"
id: foundry-agent-type-selection-c01
tags:
  - wiki
  - claim
---

### Claim: 选型主线唯一——是否需要自己控制 Agent Runtime
- **ID**：foundry-agent-type-selection-c01
- **关于**：[[foundry-agent-type-selection]]、[[agent-runtime]]
- **关于关系**：[[agent-runtime]] `grounds` [[foundry-agent-type-selection]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜旁证｜[Introducing the Microsoft Copilot harness in Foundry Agent Service](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry)
  - 推断｜2026-07-19｜支持｜[[Foundry-Agent三种形态对比与选型]]
- **复核**：2026-11-07 修订——依据：[Introducing the Microsoft Copilot harness in Foundry Agent Service](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry)

> Prompt Agent 由 Foundry 跑，Hosted Agent 由你在容器里跑，Workflow Agent 是 YAML 编排壳。所有选型问题都可归结为 Runtime 归属：不需要控制 Runtime → Prompt（80% 场景）；命中 7 条 Hosted 信号（自定义推理循环、已有框架代码、多模型编排等）→ Hosted；多 Agent 固定流程 → Workflow。

> **2026-11-07 修订**：Workflow 一档已移出官方类型；Copilot harness 进入 Foundry 后，主线“要不要自己控制 runtime / harness”不变，但分成三档——Prompt Agent（instructions 与支持的工具就够）、Prompt Agent + Microsoft Copilot harness（要 skills、托管执行、文件、子 agent，但不想自己持有 harness）、Hosted Agent（要改框架、agent loop、中间件或运行时行为）。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/旁证、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ac3ae9af
