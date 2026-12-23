---
title: "Claude Code 官方是 subagent 与 Agent teams 两档；Subagent / Runtime Task / Teammate 三层只作分析框架，Runtime Task 是 subagent 的后台运行方式"
id: claude-code-agent-subagent-c05
tags:
  - wiki
  - claim
---

### Claim: Claude Code 官方是 subagent 与 Agent teams 两档；Subagent / Runtime Task / Teammate 三层只作分析框架，Runtime Task 是 subagent 的后台运行方式
- **ID**：claude-code-agent-subagent-c05
- **关于**：[[claude-code-agent-subagent]]
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/sub-agents](https://code.claude.com/docs/en/sub-agents)
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/agent-teams](https://code.claude.com/docs/en/agent-teams)
  - 推断｜2026-04-16｜支持｜[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents；Claude Code 官方文档 Agent teams https://code.claude.com/docs/en/agent-teams

> **原论断**：Claude Code 形成三层 Agent 架构——Subagent / Runtime Task / Teammate
>
> **修订说明（2026-11-07 修订）**：三层仍可用作分析框架，但官方现在是 subagent（含 fork）/ Agent teams 两档，后台任务属 subagent 的运行方式。正文注明 Teammate 对应官方 Agent teams，Runtime Task 不是官方独立层
>
> 以下为原记录：
> 三层对比：① Subagent——一次性助手，空白 context 启动，仅返回摘要；② Runtime Task——后台槽位，异步执行长时间任务（npm install/pytest），完成后通知；③ Teammate——长期协作者，有名字和收件箱，可被 SendMessage 唤醒，支持 Shutdown/Plan Approval 等 FSM 协议。三者分别对应 learn-claude-code 的 S04、S08、S09-S12。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a710f17a
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Claude Code 形成三层 Agent 架构——Subagent / R…→Claude Code 官方是 subagent 与 Agent teams …；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 cfa59493
