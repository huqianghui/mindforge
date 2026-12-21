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
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents：每个 subagent 起始是全新隔离 context，不见父对话历史

> Parent 维持持久 messages，Child 从空 messages 开始，交互极其克制。这是最关键的架构洞察。
