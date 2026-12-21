---
title: "Claude Code 形成三层 Agent 架构——Subagent / Runtime Task / Teammate"
id: claude-code-agent-subagent-c05
tags:
  - wiki
  - claim
---

### Claim: Claude Code 形成三层 Agent 架构——Subagent / Runtime Task / Teammate
- **ID**：claude-code-agent-subagent-c05
- **关于**：[[claude-code-agent-subagent]]
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents；Claude Code 官方文档 Agent teams https://code.claude.com/docs/en/agent-teams

> **现行结论（2026-11-07 修订）**：三层仍可用作分析框架，但官方现在是 subagent（含 fork）/ Agent teams 两档，后台任务属 subagent 的运行方式。正文注明 Teammate 对应官方 Agent teams，Runtime Task 不是官方独立层
>
> 以下为原记录：
> 三层对比：① Subagent——一次性助手，空白 context 启动，仅返回摘要；② Runtime Task——后台槽位，异步执行长时间任务（npm install/pytest），完成后通知；③ Teammate——长期协作者，有名字和收件箱，可被 SendMessage 唤醒，支持 Shutdown/Plan Approval 等 FSM 协议。三者分别对应 learn-claude-code 的 S04、S08、S09-S12。
