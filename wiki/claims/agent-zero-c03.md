---
title: "Agent Zero 的核心问题是 Harness 太弱——自由 ≠ 稳定"
id: agent-zero-c03
tags:
  - wiki
  - claim
---

### Claim: Agent Zero 的核心问题是 Harness 太弱——自由 ≠ 稳定
- **ID**：agent-zero-c03
- **关于**：[[agent-zero]]、[[agent-harness]]
- **来源**：[[2026-05-07-周四]]
- **首次出现**：2026-05-07
- **最近更新**：2026-05-07
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-07｜支持｜[[2026-05-07-周四]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> Production agent 最怕四种失败模式：context drift（上下文漂移）、endless loops（死循环）、token explosion（token 爆炸）、memory corruption（记忆损坏）。Agent Zero 的自由度设计使其难以防范这些问题。从反面论证了：harness 必须存在、feedback 必须结构化、memory 必须被 regulation。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a8ca37dd
