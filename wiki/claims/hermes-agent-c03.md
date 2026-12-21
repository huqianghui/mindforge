---
title: "Hermes 支持手动触发 Skill 生成（skill_manage 工具 + CLI + 对话指令）"
id: hermes-agent-c03
tags:
  - wiki
  - claim
---

### Claim: Hermes 支持手动触发 Skill 生成（skill_manage 工具 + CLI + 对话指令）
- **ID**：hermes-agent-c03
- **关于**：[[hermes-agent]]、[[skill-pattern]]
- **关于关系**：[[hermes-agent]] `uses` [[skill-pattern]]
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Hermes skill_manage 含 create/patch/edit/delete/write_file/remove_file 六个动作，Curator 文档 https://hermes-agent.nousresearch.com/docs/user-guide/features/curator ；https://blog.dailydoseofds.com/p/hermes-agent-masterclass；hub skill 来自 agentskills.io

> 除自动学习循环外，Skill 生成可通过多种方式手动触发：直接在 `~/.hermes/skills/` 下手写 SKILL.md、对话中告诉 Agent "save this as a skill"（调用 skill_manage 工具）、从 agentskills.io 安装（hermes skills install）、或在 config.yaml 中调整学习循环参数。来源：Hermes Creating Skills 官方文档。
