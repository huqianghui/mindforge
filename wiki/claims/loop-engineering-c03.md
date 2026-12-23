---
title: "循环的形状由它的验证信号来源决定，且验证应主动\"左移\""
id: loop-engineering-c03
tags:
  - wiki
  - claim
---

### Claim: 循环的形状由它的验证信号来源决定，且验证应主动"左移"
- **ID**：loop-engineering-c03
- **关于**：[[loop-engineering]]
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

> Kilo 的 5 种内循环本质是一条按 verifier 强度排序的谱系：Compiler-Driven > Test-Driven > Runtime Debugging > Product Iteration > Review-Driven（强←确定性/即时/可自动，弱←噪声/慢/要人）。两条硬规律：① verifier 越接近确定性 ground truth，循环越能跑得紧、越能无人值守；② 验证应尽量左移——把设计约束编码成 test、把 review comment 沉淀成 lint rule，把循环从右侧（要人）推向左侧（可自动）。这是控制论"控制器只能调到传感器测得准的程度"的直接推论：Agent 产出质量的上限 = verifier 质量的上限。

## 修改记录

- 2026-12-23 12:15｜迁移（第 7 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b71843c1
