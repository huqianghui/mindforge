---
title: "Subagent Memory 为 Agent 提供独立的跨 Session 记忆空间"
id: claude-code-memory-system-c04
tags:
  - wiki
  - claim
---

### Claim: Subagent Memory 为 Agent 提供独立的跨 Session 记忆空间
- **ID**：claude-code-memory-system-c04
- **关于**：[[claude-code-memory-system]]
- **来源**：[[Claude-Code系列05：六层记忆体系]]、[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code Docs: Create custom subagents https://code.claude.com/docs/en/sub-agents ：memory 字段取值 user/project/local，启动时注入 MEMORY.md 前 200 行或 25KB

> Agent 定义文件中配置 `memory:` 字段可获得独立记忆：`project`（提交到 git）、`local`（gitignored）、`user`（跨项目）。每个 Subagent 启动时加载自己的 MEMORY.md 前 200 行。适用于需要跨 Session 追踪状态的 Agent（如知识提取器追踪已处理的日记）。
