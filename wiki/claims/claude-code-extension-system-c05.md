---
title: "入口和执行分开：Command（现为 Skill）做入口，Agent 做隔离执行——把长规范塞进入口会占满主会话上下文、不能限工具、也不能被别处复用"
id: claude-code-extension-system-c05
tags:
  - wiki
  - claim
---

### Claim: 入口和执行分开：Command（现为 Skill）做入口，Agent 做隔离执行——把长规范塞进入口会占满主会话上下文、不能限工具、也不能被别处复用
- **ID**：claude-code-extension-system-c05
- **关于**：[[claude-code-extension-system]]、[[skill-pattern]]
- **关于关系**：[[skill-pattern]] `part-of` [[claude-code-extension-system]]
- **来源**：[[Claude-Code系列04：Command、Skill与Agent]]
- **首次出现**：2026-03-16
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-03-16｜支持｜[[Claude-Code系列04：Command、Skill与Agent]]

> 以 /obsidian 为例：入口只把参数拼进一段 prompt 交给主会话，主会话再调用 obsidian-agent；agent 在全新上下文里启动，body 作为系统提示、参数作为首条用户消息，重新加载 CLAUDE.md，跑完只返回摘要。完全可以把 agent 的全部内容写进入口直接执行，但有四个代价：大量格式规范占据主会话上下文；主会话会被其他对话干扰，agent 只看到 vault 相关信息；入口只在本项目用，agent 可以被任何会话或入口调用；入口无法限制工具权限，agent 可以精确声明可用工具。三者最核心的架构差别就在上下文与权限隔离：入口和 skill 都共享主会话的上下文与全部工具，skill 只是把知识注入进来；agent 是完全隔离的。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 89e0922d
