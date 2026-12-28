---
title: "「改没改参数」硬标准只判「结果存哪」，不否认 RL 计算在发生"
id: online-learning-c05
tags:
  - wiki
  - claim
---

### Claim: 「改没改参数」硬标准只判「结果存哪」，不否认 RL 计算在发生
- **ID**：online-learning-c05
- **关于**：[[online-learning]]、[[reinforcement-learning]]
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
- **限定**：[[online-learning-c02]] — 硬标准只判结果存哪，不否认 RL 计算在发生

> JitRL 自称 "Continual Learning Without Gradient Updates"，用本页那条"改没改参数"硬标准一测，会被判成"不改参数 → harness"。但这里要修正一个误读：**硬标准只回答"改进的结果存在哪"，从不是在说"这里没有 RL 计算"**。JitRL 算 $\hat Q-\hat V$（带基线的 advantage，见 [[advantage-function]]）、做 KL 正则的策略改进，是货真价实的 RL（非参数 GPI，见 [[reinforcement-learning]]）——它只是把改进存进外部 memory、在 logits 上瞬时生效，没写回权重。所以经典 RL 焊死的"策略改进"与"参数更新"被 JitRL 拆开了：硬标准判的是后者（身体），不否认前者（大脑）在运作。结论——"改没改参数"是个有用但**粗糙的投影**，够用来区分伪在线学习（harness）与真在线学习，但不够刻画"不改参数却在做 RL"这种新物种。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0703eb17
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 online-learning `contrasts` reinforceme…→online-learning `contrasts` reinforceme…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 a4714e81
