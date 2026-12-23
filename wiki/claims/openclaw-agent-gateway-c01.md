---
title: "Agent 本质上是一个循环，不是单次推理"
id: openclaw-agent-gateway-c01
tags:
  - wiki
  - claim
---

### Claim: Agent 本质上是一个循环，不是单次推理
- **ID**：openclaw-agent-gateway-c01
- **关于**：[[openclaw-agent-gateway]]、[[openclaw-five-stage-gateway]]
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
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep wiki/Notes/paper 关键词，未见相反表述）；关键词 agent loop / stop_reason

> 模型通过 stop_reason 决定何时停止，工具调用是简单 dispatch table（name-to-function mapping）。这种简洁性常被框架抽象掩盖。

> 2026-12-23 合并重复 Claim：openclaw-five-stage-gateway-c01 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 12b8dd9a
- 2026-12-23 11:42｜Claude Code（合并重复）｜关于 [[openclaw-agent-gateway]]→[[openclaw-agent-gateway]]、[[openclaw-f…；引文改写｜不变｜同一论断重复建了多条，按 extractor 规则并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 0defcd07
