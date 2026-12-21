---
title: "自定义 Command 已并入 Skill——扩展体系是 Skill 加 Agent，Plugin 负责打包分发"
id: claude-code-extension-system-c01
tags:
  - wiki
  - claim
---

### Claim: 自定义 Command 已并入 Skill——扩展体系是 Skill 加 Agent，Plugin 负责打包分发
- **ID**：claude-code-extension-system-c01
- **关于**：[[claude-code-extension-system]]、[[skill-pattern]]
- **关于关系**：[[skill-pattern]] `part-of` [[claude-code-extension-system]]
- **来源**：[[Claude-Code系列04：Command、Skill与Agent]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Skills https://code.claude.com/docs/en/skills

> **现行结论（2026-11-07 修订）**：官方文档：自定义 commands 已合并进 skills，`.claude/commands/x.md` 与 `skills/x/SKILL.md` 都创建 /x。正文改为「Command 并入 Skill，两层加 Agent」，三层说法降为两层加独立角色
>
> 以下为原记录：
> Command 是 prompt 模板（快捷入口，共享主 session context），Skill 是知识注入（被动触发，AI 自动判断加载），Agent 是独立角色（独立 context window，可限制工具和模型）。
