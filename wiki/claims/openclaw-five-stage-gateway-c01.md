---
title: "Agent 本质上是一个循环，不是单次推理"
id: openclaw-five-stage-gateway-c01
tags:
  - wiki
  - claim
---

### Claim: Agent 本质上是一个循环，不是单次推理
- **ID**：openclaw-five-stage-gateway-c01
- **关于**：[[openclaw-five-stage-gateway]]
- **来源**：[[OpenClaw架构解读]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-13｜支持｜[[OpenClaw架构解读]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 agent loop（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 模型通过 stop_reason 决定何时停止，工具调用是简单 dispatch table（name-to-function mapping）。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 516de8d4
