---
title: "TodoWrite 是 harness 的 planning 机制"
id: agent-loop-architecture-c03
tags:
  - wiki
  - claim
---

### Claim: TodoWrite 是 harness 的 planning 机制
- **ID**：agent-loop-architecture-c03
- **关于**：[[agent-loop-architecture]]、[[agent-harness]]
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
- **复核**：2026-11-07 修订——依据：官方仓库 s05_todo_write / 旧版 s03 TodoWrite 仍在（https://github.com/shareAI-lab/learn-claude-code）；但『连续 3 轮提醒』等细节本轮未在 README 层面核实

> **原论断**：TodoWrite 是 harness "行为纠偏"能力的首次展现
>
> **修订说明（2026-11-07 修订）**：TodoWrite 仍是 planning 机制（现仓库章节为 s05_todo_write，旧 12-session 版为 s03），提醒阈值细节标注未复核
>
> 以下为原记录：
> 引入任务追踪后，model 被强制同一时间只有一个 in_progress 任务；连续 3 轮不调用 todo 工具时系统自动注入提醒。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 51c38d35
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 TodoWrite 是 harness "行为纠偏"能力的首次展现→TodoWrite 是 harness 的 planning 机制；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 834e96df
