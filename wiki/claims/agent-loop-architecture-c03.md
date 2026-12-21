---
title: "TodoWrite 是 harness \"行为纠偏\"能力的首次展现"
id: agent-loop-architecture-c03
tags:
  - wiki
  - claim
---

### Claim: TodoWrite 是 harness "行为纠偏"能力的首次展现
- **ID**：agent-loop-architecture-c03
- **关于**：[[agent-loop-architecture]]、[[agent-harness]]
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：官方仓库 s05_todo_write / 旧版 s03 TodoWrite 仍在（https://github.com/shareAI-lab/learn-claude-code）；但『连续 3 轮提醒』等细节本轮未在 README 层面核实

> **现行结论（2026-11-07 修订）**：TodoWrite 仍是 planning 机制（现仓库章节为 s05_todo_write，旧 12-session 版为 s03），提醒阈值细节标注未复核
>
> 以下为原记录：
> 引入任务追踪后，model 被强制同一时间只有一个 in_progress 任务；连续 3 轮不调用 todo 工具时系统自动注入提醒。
