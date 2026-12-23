---
title: "harness 建后不能互转，是建 agent 时唯一的不可逆选择——官方现列 Microsoft Copilot、Customer Conversation、Standard 三种"
id: copilot-studio-harness-selection-c01
tags:
  - wiki
  - claim
---

### Claim: harness 建后不能互转，是建 agent 时唯一的不可逆选择——官方现列 Microsoft Copilot、Customer Conversation、Standard 三种
- **ID**：copilot-studio-harness-selection-c01
- **关于**：[[copilot-studio-harness-selection]]、[[agent-harness]]
- **关于关系**：[[copilot-studio-harness-selection]] `uses` [[agent-harness]]
- **来源**：[[Copilot-Studio系列03：四种Harness对比与选型]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列03：四种Harness对比与选型]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **复核**：2026-11-24 修订——依据：[Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)（官方现列三种：Microsoft Copilot、Customer Conversation、Standard）；"建后不能互转"本轮未见官方变更说明，维持；New agent 菜单四个入口的对照是 2026-10-27 的界面
- **限定**：[[harness-engineering-c17]] — harness 建后不能互转，"换 harness"要重建 agent；对方已据此补上限定（原为冲突 #4）
- **支持**：[[harness-portability-spectrum-c06]] — 官方现列三种 harness，对方的运行时映射已据此标为 2026-10 口径（原为冲突 #10）

> **原论断**：harness 建后不能互转，是建 agent 时唯一的不可逆选择——2026-10 时新建 agent 默认是 GitHub Copilot harness（现称 Microsoft Copilot harness）
>
> **修订说明（2026-11-24 修订）**：harness 仍是建 agent 时最关键、不可逆的选择（本轮未见可以互转的说明）。但组成变了：官方现在列三种——Microsoft Copilot harness、Customer Conversation harness、Standard harness；下面"四个入口对应四种 harness"的菜单对照（含 Copilot Chat 一项）是 2026-10-27 的界面，界面可能已随口径变化，以实际菜单的 Powered by 为准。
>
> 原记录：New agent 下拉菜单四个入口正好对应四种 harness：Agent（GitHub Copilot，按钮默认动作）、Customer Assist Agent（Customer Conversation）、Microsoft Copilot agent（Copilot Chat，新标签页打开）、Agent（Standard，"Other ways to build" 最后一项）；菜单上的小硬币图标即按 Credits 计费。已有 agent 看 Agents 列表的 Powered by 列。名字（如 "Voice Assistant"）不代表 harness。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f6f1164c
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 harness 建后不能互转，是建 agent 时唯一的不可逆选择——2026…→harness 建后不能互转，是建 agent 时唯一的不可逆选择——官方现列…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 23a9f81d
