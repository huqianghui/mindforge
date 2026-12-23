---
title: "融合 Skill 的正确架构是编排层而非合并层"
id: skill-creator-orchestration-c01
tags:
  - wiki
  - claim
---

### Claim: 融合 Skill 的正确架构是编排层而非合并层
- **ID**：skill-creator-orchestration-c01
- **关于**：[[skill-creator-orchestration]]
- **来源**：[[用Skill-Creator打造CSA演示工具|使用Skill-Creator融合多个PPT Skill]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/plugins](https://code.claude.com/docs/en/plugins)
  - 推断｜2026-04-13｜支持｜[[用Skill-Creator打造CSA演示工具|使用Skill-Creator融合多个PPT Skill]]
- **复核**：2026-11-07 确认——依据：作者的 Skill-Creator 融合实测，库内无后续修订；编排层思路与 Claude Code 官方「plugin 打包多 skill」一致 Claude Code 官方文档 Plugins https://code.claude.com/docs/en/plugins

> 不复制子 skill 代码，而是作为智能编排层通过 Decision Framework 做路由。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2035cdbe
