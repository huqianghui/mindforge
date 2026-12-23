---
title: "Subagent 的上下文与主 session 隔离、只返回摘要；fork 是例外，继承父对话"
id: claude-code-agent-subagent-c02
tags:
  - wiki
  - claim
---

### Claim: Subagent 的上下文与主 session 隔离、只返回摘要；fork 是例外，继承父对话
- **ID**：claude-code-agent-subagent-c02
- **关于**：[[claude-code-agent-subagent]]
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/sub-agents](https://code.claude.com/docs/en/sub-agents)
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/agent-teams](https://code.claude.com/docs/en/agent-teams)
  - 推断｜2026-04-13｜支持｜[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents；Claude Code 官方文档 Agent teams https://code.claude.com/docs/en/agent-teams

> **原论断**：Subagent Context 与主 session 完全隔离
>
> **修订说明（2026-11-07 修订）**：核心成立（独立 context、只返回摘要）。补充：官方现在区分 fork，fork 继承父对话而非空白启动；另外被命名的 subagent 之间可互发消息。正文加「fork 例外」
>
> 以下为原记录：
> 仅传递 prompt 参数，无对话历史、无主 session 上下文，返回时中间过程全部丢弃仅返回摘要。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a8cbb835
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Subagent Context 与主 session 完全隔离→Subagent 的上下文与主 session 隔离、只返回摘要；fork 是…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 15c712bd
