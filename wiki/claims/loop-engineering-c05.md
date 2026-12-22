---
title: "Ralph Loop 是外循环里\"单任务执行\"那一格的一种可插拔实现"
id: loop-engineering-c05
tags:
  - wiki
  - claim
---

### Claim: Ralph Loop 是外循环里"单任务执行"那一格的一种可插拔实现
- **ID**：loop-engineering-c05
- **关于**：[[loop-engineering]]
- **来源**：[[Loop-Engineering系列01：概念澄清]]
- **首次出现**：2026-06-15
- **最近更新**：2026-06-15
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Ralph Loop 与外循环是被包含关系，不在一个层面。Ralph Loop 不发现新工作（任务人喂进去，只管磨到 done/not done），外循环的第一步就是自己发现该干什么。Ralph Loop、AutoResearch、Kilo 的 5 种内循环是同一层——都是"单任务怎么收敛"的不同策略，区别在 verifier 强度和有没有 selection 机制（Ralph 无 selection，AutoResearch 有）。外循环高它们一层，只管怎么发现任务、隔离派发、独立验证、跨轮记忆。
