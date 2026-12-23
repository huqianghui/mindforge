---
title: "所有框架共享错误假设 context = state"
id: context-explosion-c05
tags:
  - wiki
  - claim
---

### Claim: 所有框架共享错误假设 context = state
- **ID**：context-explosion-c05
- **关于**：[[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 正确做法应是 state 外部存储 + context 按需投影（projection）。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b4f49b7d
