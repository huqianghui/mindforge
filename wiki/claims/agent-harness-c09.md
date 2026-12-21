---
title: "Claude Code 的设计潜台词是\"强模型、弱规则\"——loop 不做决策、Memory / Rules / Skills 都只是递到模型面前的建议，hooks 是唯一绕过模型的确定性控制点，permission 留给高风险动作的人工确认"
id: agent-harness-c09
tags:
  - wiki
  - claim
---

### Claim: Claude Code 的设计潜台词是"强模型、弱规则"——loop 不做决策、Memory / Rules / Skills 都只是递到模型面前的建议，hooks 是唯一绕过模型的确定性控制点，permission 留给高风险动作的人工确认
- **ID**：agent-harness-c09
- **关于**：[[agent-harness]]
- **来源**：[[Claude-Code系列01：核心概念与设计哲学]]、[[Claude-Code系列05：六层记忆体系]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）

> Claude Code 刻意选"弱结构 + 强模型"：规则和结构只是提示增强而不是强制约束。后果逐项看——Memory 不是数据库、Rules 是模型决定是否采纳的"弱条件触发"、Skills 的触发时机由模型判断、loop 本身不判断该不该调工具或是否完成；只有 hooks 由代码直接执行，是整个系统里唯一能强制的机制；permission 是"模型做决策、高风险由人批"的平衡点。追求"强结构 + 可控行为"的用户会和这个选择持续冲突，很多"像 bug"的行为（规则没被遵守、skill 没触发）都出在这里。对 harness 设计的含义：要确定性的地方用代码（hook、外部门禁），不要指望在提示层写更多规则。Memory 的 framing 证据见 [[claude-code-memory-system]]。
