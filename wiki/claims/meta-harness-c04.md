---
title: "Harness 优化本质上是一个搜索问题"
id: meta-harness-c04
tags:
  - wiki
  - claim
---

### Claim: Harness 优化本质上是一个搜索问题
- **ID**：meta-harness-c04
- **关于**：[[meta-harness]]、[[agent-harness]]、[[harness-engineering]]
- **关于关系**：[[meta-harness]] `extends` [[agent-harness]]；[[meta-harness]] `extends` [[harness-engineering]]
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **最近核实**：2026-04-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-16｜支持｜[[2026-04-16-Meta-Harness]]
  - 实验论文｜2026-04-16｜支持｜[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)｜论文原文；论文阅读笔记见来源
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 手工设计 Harness 是当前 AI 系统的主要瓶颈。HumanLayer 博客结论："it's not a model problem. It's a configuration problem." Meta-Harness 将这个手工试错过程自动化为 Propose → Evaluate → Log → Repeat 的搜索循环，约 20 轮迭代、每轮约 3 个候选、总计约 60 个 Harness 变体。

> 2026-12-23 合并重复 Claim：harness-engineering-c09 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 493124a0
- 2026-12-23 11:45｜Claude Code（合并重复）｜关于 meta-harness、agent-harness→meta-harness、agent-harness、ha…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 17f4fe8e
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 agent-harness `extends` meta-harness→agent-harness `extends` meta-harness；me…｜不变｜补「关于关系」：这条 Claim 说明了 meta-harness extends harness-engineering｜校验 24ace8e6
- 2026-12-23 22:12｜人工（用户裁决，Claude Code 执行）｜关于关系 agent-harness `extends` meta-harness；me…→meta-harness `extends` agent-harness；me…｜不变｜关于关系随边改向：meta-harness extends agent-harness｜校验 f14f7d7d
