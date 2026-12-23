---
title: "图不总是更省——单轮通过率低于约 50% 时并行图比顺序循环更贵，该盯的指标是 cost per successful completion"
id: loop-engineering-c14
tags:
  - wiki
  - claim
---

### Claim: 图不总是更省——单轮通过率低于约 50% 时并行图比顺序循环更贵，该盯的指标是 cost per successful completion
- **ID**：loop-engineering-c14
- **关于**：[[loop-engineering]]
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-08-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-07｜支持｜[[Graph-Engineering的三重含义]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Flowtivity 的成本推导：3 个 reviewer 并行使 wall-clock 缩到 1/3 但 token 是 3 份。单轮通过率 50% 时循环与图都约 2 轮 6 次调用，图纯赚 wall-clock；通过率 30% 时两者都约 3.3 轮，但图的每轮 token 是 3 倍——全体 reviewer 反复重跑，图比顺序循环更贵。配套决策矩阵（2×2：任务复杂度 × 并发需求）：只有"复杂任务 + 高并发需求"象限才上图，经验法则是任务有 3 个以上互相独立的验证步骤 + 复杂条件路由。监控指标是 cost per successful completion 而非 wall-clock。这给本页"何时做成外循环的三特征"补上了成本侧判据：循环升级为图（并行化）前先看单轮通过率。

## 修改记录

- 2026-12-23 12:15｜迁移（第 7 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 54a12975
