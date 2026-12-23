---
title: "Autopilot 是阶段可配置的工作流，各阶段可指定 executor"
id: oh-my-claude-code-c04
tags:
  - wiki
  - claim
---

### Claim: Autopilot 是阶段可配置的工作流，各阶段可指定 executor
- **ID**：oh-my-claude-code-c04
- **关于**：[[oh-my-claude-code]]
- **来源**：[[Vibe-Coding系列10：oh-my-claude-code|Vibe Coding系列10]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/yeachan-heo/oh-my-claudecode](https://github.com/yeachan-heo/oh-my-claudecode)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列10：oh-my-claude-code|Vibe Coding系列10]]
- **复核**：2026-11-07 修订——依据：OMC 官方仓库 https://github.com/yeachan-heo/oh-my-claudecode

> **原论断**：Autopilot 运行时动态决策四大能力
>
> **修订说明（2026-11-07 修订）**：autopilot 现为 stages 可配置工作流，能指定各阶段 executor；「四大能力」逐条名称未在官方 README 核到，正文改写为官方描述（可配置阶段、team 并行、reviewer 判定文件驱动状态转换）
>
> 以下为原记录：
> Shared State 追踪、Role Routing 自动选模型、Persistent Execution Loop 反复验证、Parallel Task Distribution 多 worker 并行。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 80ef2a3e
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Autopilot 运行时动态决策四大能力→Autopilot 是阶段可配置的工作流，各阶段可指定 executor；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 1f814f96
