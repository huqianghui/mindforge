---
title: "Curator 系统管理 Agent 自动创建的 Skill 生命周期（active → stale → archived）"
id: hermes-agent-c02
tags:
  - wiki
  - claim
---

### Claim: Curator 系统管理 Agent 自动创建的 Skill 生命周期（active → stale → archived）
- **ID**：hermes-agent-c02
- **关于**：[[hermes-agent]]、[[skill-pattern]]
- **关于关系**：[[hermes-agent]] `uses` [[skill-pattern]]
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Hermes 官方 Curator 文档 https://hermes-agent.nousresearch.com/docs/user-guide/features/curator：interval 168h(7天)、min_idle 2h、只管 agent-created skill、永不自动删除只归档

> Curator 跟踪每个 Skill 的查看次数、使用次数、修补次数。触发条件：距上次运行 7+ 天 且 Agent 空闲 2+ 小时。会 fork 辅助 LLM 实例进行审查，提出合并建议或修补 drift。永不自动删除，最坏是归档（可恢复）。仅审查 Agent 自动创建的 Skill，不动 bundled 和 hub-installed 的。来源：Hermes 官方 Curator 文档。
