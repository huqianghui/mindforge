---
title: "CLAUDE.md 最佳实践——精简行为规则 + 引用详细文档"
id: claude-code-memory-system-c03
tags:
  - wiki
  - claim
---

### Claim: CLAUDE.md 最佳实践——精简行为规则 + 引用详细文档
- **ID**：claude-code-memory-system-c03
- **关于**：[[claude-code-memory-system]]
- **来源**：[[Claude-Code系列05：六层记忆体系]]、[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/memory](https://code.claude.com/docs/en/memory)
  - 推断｜2026-04-13｜支持｜[[Claude-Code系列05：六层记忆体系]]
  - 推断｜2026-04-13｜支持｜[[2026-04-13-周一]]
- **复核**：2026-11-07 确认——依据：Claude Code Docs: Memory https://code.claude.com/docs/en/memory ：CLAUDE.md 超 200 行消耗更多上下文并可能降低遵循度，建议路径规则或精简

> CLAUDE.md 每次对话完整加载占用上下文窗口。最佳实践：只保留行为规则摘要和 Agent 路由表，详细格式规范/工作流程通过 reference 指向 agent 文件和项目文档。本 vault 从 176 行精简到 98 行后效果更好。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5a77daf2
