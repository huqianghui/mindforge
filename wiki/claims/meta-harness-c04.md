---
title: "Harness 优化本质上是一个搜索问题"
id: meta-harness-c04
tags:
  - wiki
  - claim
---

### Claim: Harness 优化本质上是一个搜索问题
- **ID**：meta-harness-c04
- **关于**：[[meta-harness]]、[[agent-harness]]
- **关于关系**：[[agent-harness]] `extends` [[meta-harness]]
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 手工设计 Harness 是当前 AI 系统的主要瓶颈。HumanLayer 博客结论："it's not a model problem. It's a configuration problem." Meta-Harness 将这个手工试错过程自动化为 Propose → Evaluate → Log → Repeat 的搜索循环，约 20 轮迭代、每轮约 3 个候选、总计约 60 个 Harness 变体。
