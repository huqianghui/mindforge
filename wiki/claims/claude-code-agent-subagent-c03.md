---
title: "\"Process isolation gives context isolation for free\""
id: claude-code-agent-subagent-c03
tags:
  - wiki
  - claim
---

### Claim: "Process isolation gives context isolation for free"
- **ID**：claude-code-agent-subagent-c03
- **关于**：[[claude-code-agent-subagent]]
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/sub-agents：每个](https://code.claude.com/docs/en/sub-agents：每个)
  - 推断｜2026-04-13｜支持｜[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **复核**：2026-11-07 确认——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents：每个 subagent 起始是全新隔离 context，不见父对话历史

> Parent 维持持久 messages，Child 从空 messages 开始，交互极其克制。这是最关键的架构洞察。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9820ef7d
