---
title: "learn-claude-code 已重构为 s01–s17，原三梯队划分需重写"
id: agent-loop-architecture-c04
tags:
  - wiki
  - claim
---

### Claim: learn-claude-code 已重构为 s01–s17，原三梯队划分需重写
- **ID**：agent-loop-architecture-c04
- **关于**：[[agent-loop-architecture]]
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **复核**：2026-11-07 修订——依据：官方仓库现为 s01–s17（含 s15 integrated harness、s16 workflow runtime、s17 goal loop），旧 12 课保留在 agents/ 与 docs/ 过渡目录：https://github.com/shareAI-lab/learn-claude-code；另见 wytheglobal 备份 README（2026.04.14 版 s00–s19 分章）

> **原论断**：learn-claude-code 的 12 session 分三梯队
>
> **修订说明（2026-11-07 修订）**：旧 12 session 三梯队分法仍可作历史描述，但上游已重构为 s01–s17（含权限、hooks、MCP/plugin、workflow runtime、goal loop），需注明版本差异并重写梯队划分
>
> 以下为原记录：
> 基础层（Agent 能做什么）、隔离层（怎么管理注意力）、协作层（多 Agent 怎么协同），对应 Claude Code 从 Agent Loop 到 Teams/Worktree 的完整机制。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c9f67536
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 learn-claude-code 的 12 session 分三梯队→learn-claude-code 已重构为 s01–s17，原三梯队划分需重写；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 3c562728
