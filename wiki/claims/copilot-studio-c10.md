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
- **最近更新**：2026-10-29
- **最近核实**：2026-10-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-28｜支持｜[[Copilot-Studio系列07：如何确认是Agent在回答]]｜步骤：声明式 agent 不在 bot 表，门户地址带 agentBackend=cosmos
  - 推断｜2026-10-28｜支持｜[[Copilot-Studio系列03：四种Harness对比与选型]]

> 门户地址带 `agentBackend=cosmos`，在 `bot` 表里查不到；配置页里没有选模型的地方；从 New agent 下拉选 Microsoft Copilot agent 会在新标签页打开不同编辑器。和 Standard 一样有 titleId，只能由人在 M365 Copilot 里经链接直接用，程序调不到。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9fa3bf36
- 2026-12-28 09:47｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 aabd0c03
