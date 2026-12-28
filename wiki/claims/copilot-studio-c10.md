---
title: "Copilot Chat 声明式 agent 不是\"轻量版 Standard\"——它不在 Dataverse `bot` 表里、由 M365 Copilot 编排器执行、不能选模型"
id: copilot-studio-c10
tags:
  - wiki
  - claim
---

### Claim: Copilot Chat 声明式 agent 不是"轻量版 Standard"——它不在 Dataverse `bot` 表里、由 M365 Copilot 编排器执行、不能选模型
- **ID**：copilot-studio-c10
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列07：如何确认是Agent在回答]]、[[Copilot-Studio系列03：四种Harness对比与选型]]
- **首次出现**：2026-10-28
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-28｜支持｜[[Copilot-Studio系列07：如何确认是Agent在回答]]｜步骤：声明式 agent 不在 bot 表，门户地址带 agentBackend=cosmos
  - 推断｜2026-10-28｜支持｜[[Copilot-Studio系列03：四种Harness对比与选型]]
  - 官方文档｜2026-12-28｜支持｜[Agents for Microsoft 365 Copilot（声明式与自定义引擎对比）](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/decision-guide)｜Declarative agents：Use Copilot's orchestrator and foundation model. No additional hosting is required；Customization：Limited to Copilot's orchestrator and models
- **复核**：2026-12-28 修订——依据：copilot-studio-c06 / copilot-studio-harness-selection-c03 的 12-28 复测依据

> 门户地址带 `agentBackend=cosmos`，在 `bot` 表里查不到；配置页里没有选模型的地方；从 New agent 下拉选 Microsoft Copilot agent 会在新标签页打开不同编辑器。和 Standard 一样有 titleId；但它只跑在 M365 Copilot 里，只能由人经链接直接用，Copilot Studio Connector 调不到它（Standard 的已发布 agent 则可以经 Connector 同步调用）。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9fa3bf36
- 2026-12-28 09:47｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 aabd0c03
- 2026-12-28 15:18｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Agents for Microsoft…；新增证据 官方文档/支持｜状态 stale→active｜确认：官方对比页写明声明式 agent 用 Copilot 的编排器与基础模型、定制限于此；不在 bot 表为本人实测｜校验 0c38d8ef
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜复核 2026-12-28 确认——依据：[Agents for Microsoft…→2026-12-28 修订——依据：copilot-studio-c06 / …；引文改写｜不变｜修订：冲突 #4：措辞——程序调不到指 Copilot Studio Connector 调不到它，Standard 则可以｜校验 c26d0bfe
