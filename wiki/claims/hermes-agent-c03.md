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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[hermes-agent.nousresearch.com/docs/user-guide/feat](https://hermes-agent.nousresearch.com/docs/user-guide/features/curator)｜项目官方
  - 第三方文章｜2026-11-07｜支持｜[blog.dailydoseofds.com/p/hermes-agent-masterclass](https://blog.dailydoseofds.com/p/hermes-agent-masterclass)
  - 推断｜2026-05-07｜支持｜[[Hermes-Agent与OpenClaw对比]]
- **复核**：2026-11-07 确认——依据：Hermes skill_manage 含 create/patch/edit/delete/write_file/remove_file 六个动作，Curator 文档 https://hermes-agent.nousresearch.com/docs/user-guide/features/curator ；https://blog.dailydoseofds.com/p/hermes-agent-masterclass；hub skill 来自 agentskills.io

> 除自动学习循环外，Skill 生成可通过多种方式手动触发：直接在 `~/.hermes/skills/` 下手写 SKILL.md、对话中告诉 Agent "save this as a skill"（调用 skill_manage 工具）、从 agentskills.io 安装（hermes skills install）、或在 config.yaml 中调整学习循环参数。来源：Hermes Creating Skills 官方文档。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、第三方文章/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e345482b
