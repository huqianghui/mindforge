---
title: "必须用 CLAUDE.md 声明式路由消除 skill 匹配歧义"
id: three-layer-plugin-architecture-c04
tags:
  - wiki
  - claim
---

### Claim: 必须用 CLAUDE.md 声明式路由消除 skill 匹配歧义
- **ID**：three-layer-plugin-architecture-c04
- **关于**：[[three-layer-plugin-architecture]]
- **来源**：[[Vibe-Coding系列09：开源框架融合实践|Vibe Coding系列09]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code 官方 skills 文档：skill 的 name 与 description 常驻 context 用于匹配，CLAUDE.md 作为持久指令加载 Claude Code 官方文档 Skills https://code.claude.com/docs/en/skills（路由表有效性属作者实践，官方未直接背书「必须」）

> Claude Code 遇到泛指令时按路由表查表执行而非随机匹配。
