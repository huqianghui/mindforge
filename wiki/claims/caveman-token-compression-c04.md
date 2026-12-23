---
title: "Caveman 通过三重防线解决长对话中的风格回退问题"
id: caveman-token-compression-c04
tags:
  - wiki
  - claim
---

### Claim: Caveman 通过三重防线解决长对话中的风格回退问题
- **ID**：caveman-token-compression-c04
- **关于**：[[caveman-token-compression]]
- **来源**：[[Caveman系列01：深度解析]]
- **首次出现**：2026-04-30
- **最近更新**：2026-04-30
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-30｜支持｜[[Caveman系列01：深度解析]]
- **复核**：2026-11-07 待定——依据：本轮未取到 Caveman hook/状态文件实现的官方源码说明（仅知有 SessionStart 插件自启）

> 第一层：规则文本持续性声明（"ACTIVE EVERY RESPONSE"）；第二层：UserPrompt Hook 每轮输出 per-turn reinforcement；第三层：.caveman-active 状态文件跨轮次通信。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5b2f22d1
