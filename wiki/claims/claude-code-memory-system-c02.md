---
title: "Auto Memory 是 Claude Code 最独特的跨 Session 记忆机制"
id: claude-code-memory-system-c02
tags:
  - wiki
  - claim
---

### Claim: Auto Memory 是 Claude Code 最独特的跨 Session 记忆机制
- **ID**：claude-code-memory-system-c02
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
- **复核**：2026-11-07 确认——依据：Claude Code Docs: Memory https://code.claude.com/docs/en/memory ：MEMORY.md 启动加载前 200 行或 25KB，worktree 间共享，topic 文件按需读取；四类分法（user/feedback/project/reference）本轮未核对

> Auto Memory 存储于 `~/.claude/projects/<project-path>/memory/`，MEMORY.md 索引文件启动时加载前 200 行/25KB，主题文件按需读取。记忆分 4 类：user（用户画像）、feedback（行为纠正/确认）、project（项目进展）、reference（外部指针）。同一 git repo 的所有 worktree 共享 memory 目录。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 09cd982b
