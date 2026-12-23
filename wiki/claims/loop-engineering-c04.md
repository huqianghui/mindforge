---
title: "Loop Engineering 横切了 Harness 的边界——一半是旧（内循环），一半是新（外循环）"
id: loop-engineering-c04
tags:
  - wiki
  - claim
---

### Claim: Loop Engineering 横切了 Harness 的边界——一半是旧（内循环），一半是新（外循环）
- **ID**：loop-engineering-c04
- **关于**：[[loop-engineering]]、[[agent-harness]]
- **关于关系**：[[loop-engineering]] `extends` [[agent-harness]]
- **来源**：[[Loop-Engineering系列01：概念澄清]]
- **首次出现**：2026-06-15
- **最近更新**：2026-06-15
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-15｜支持｜[[Loop-Engineering系列01：概念澄清]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Loop Engineering 不是 Harness 的同义词，也不是干净的子集或超集，而是从"反馈"视角横切了 Harness 的内部与上层：内循环 ⊂ Harness（六层架构的 L6 Eval 反馈层就是内循环实现，这部分是 Harness 的复述）；外循环 ⊃ Harness（把"多个单 Agent + 各自的 Harness"编排成自治系统，这一层在传统 Harness 叙事里缺位——Harness 默认有人在轮次之间盯着，外循环把这个人也抽掉了）。

## 修改记录

- 2026-12-23 12:15｜迁移（第 7 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2aa7abb9
