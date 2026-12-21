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
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者的 Skill-Creator 融合实测，库内无后续修订；编排层思路与 Claude Code 官方「plugin 打包多 skill」一致 Claude Code 官方文档 Plugins https://code.claude.com/docs/en/plugins

> 不复制子 skill 代码，而是作为智能编排层通过 Decision Framework 做路由。
