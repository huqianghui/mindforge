---
title: "不是每个角色都需要独立的 agent 定义——prompt 每次动态生成的角色用通用 agent 加模板，prompt 固定的角色才写成专用 agent 文件"
id: claude-code-extension-system-c06
tags:
  - wiki
  - claim
---

### Claim: 不是每个角色都需要独立的 agent 定义——prompt 每次动态生成的角色用通用 agent 加模板，prompt 固定的角色才写成专用 agent 文件
- **ID**：claude-code-extension-system-c06
- **关于**：[[claude-code-extension-system]]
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

> Superpowers 插件里的三种经典 subagent 角色：implementer 和 spec-reviewer 都是通用 agent 加动态 prompt 模板（每个任务的 prompt 不同，spec-reviewer 以"不信任 implementer"的立场做角色对抗），code-reviewer 才是固定系统提示的专用 agent。判断依据是 prompt 是否随任务变化：变化就用模板，固定才值得单独定义、单独限工具和模型。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 98bed6ce
