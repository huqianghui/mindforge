---
title: "skill 是唯一跨 harness 可移植的资产载体——Superpowers 多宿主 bootstrap 实证"
id: harness-portability-spectrum-c02
tags:
  - wiki
  - claim
---

### Claim: skill 是唯一跨 harness 可移植的资产载体——Superpowers 多宿主 bootstrap 实证
- **ID**：harness-portability-spectrum-c02
- **关于**：[[harness-portability-spectrum]]、[[agent-harness]]、[[skill-pattern]]
- **关于关系**：[[harness-portability-spectrum]] `extends` [[agent-harness]]；[[agent-harness]] `extends` [[harness-portability-spectrum]]
- **来源**：[[Vibe-Coding系列14：Harness框架的Skill化收敛]]
- **首次出现**：2026-08-20
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Superpowers 官方 RELEASE-NOTES https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md 含 Harness Support 章节（Hermes Agent、Grok Build CLI、Devin CLI；另有 Pi、Antigravity、Kimi Code）；仓库含 .claude/.codex/.hermes 等多宿主插件目录 https://github.com/obra/superpowers

> Superpowers 6.3.0 release notes 明确列出 Harness Support 章节（Hermes Agent、Grok Build CLI、Antigravity、Pi、Codex……），同一套 skills 通过不同 bootstrap 机制注入各家 harness；仓库同时存在 `CLAUDE.md`、`AGENTS.md`、`GEMINI.md` 三个入口文件——一份方法论、多个宿主。一旦资产押注在 skill 上，agent/command/hook 这些绑定单一宿主的机制就成了拖累跨平台发布的死重。这是 Harness 框架 Skill 化收敛的第三个（结构性）原因。Foundry 侧共振：Prompt/Hosted Agent 的 Skill support 双 Yes——skill 正在成为跨 harness 的行业通用格式。
