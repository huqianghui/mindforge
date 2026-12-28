---
title: "经典 RL 把「策略改进」与「参数更新」焊死，JitRL 证明二者可拆开"
id: reinforcement-learning-c08
tags:
  - wiki
  - claim
---

### Claim: 经典 RL 把「策略改进」与「参数更新」焊死，JitRL 证明二者可拆开
- **ID**：reinforcement-learning-c08
- **关于**：[[reinforcement-learning]]、[[online-learning]]
- **关于关系**：[[online-learning]] `contrasts` [[reinforcement-learning]]
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **最近核实**：2026-07-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-07｜支持｜[[2026-07-06-CL-RL全景与JitRL]]
  - 实验论文｜2026-07-07｜支持｜[Just-In-Time Reinforcement Learning（arXiv 2601.18510）](https://arxiv.org/html/2601.18510v3)｜论文原文；阅读笔记见来源
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳
- **限定**：[[online-learning-c02]] — JitRL 把策略改进与参数更新拆开，"改没改参数"的硬标准只在"结果存哪"这一轴上成立

> "一个方法自称 learning 却不改参数"之所以绕，是两个不同问题被混成一个：**轴 A**（在不在做 RL 式的策略改进？）与**轴 B**（改进有没有写回参数？）。经典 RL 的信条是"通过改参数来改进策略"——两轴焊成一件事。JitRL 把它们撬开：保留 RL 的大脑（advantage-based 改进目标），扔掉 RL 惯用的身体（对权重求梯度），把学到的东西存进外部持久 memory、只在 logits 上瞬时生效。所以 [[online-learning]] 那条"改没改参数"的硬标准只在回答轴 B（结果存哪），从不是在说"这里没有 RL 计算"。这也接上一个更细的判据：判断学习的关键不只是"改没改参数"，而是"学到的知识存在哪"（见 [[online-learning]] 的存储位面 Claim）。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e02a28ee
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 reinforcement-learning `contrasts` onli…→online-learning `contrasts` reinforceme…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 28896d92
