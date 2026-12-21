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
- **关于关系**：[[reinforcement-learning]] `contrasts` [[online-learning]]；[[online-learning]] `contrasts` [[reinforcement-learning]]
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳
- **限定**：[[online-learning-c02]] — JitRL 把策略改进与参数更新拆开，"改没改参数"的硬标准只在"结果存哪"这一轴上成立

> "一个方法自称 learning 却不改参数"之所以绕，是两个不同问题被混成一个：**轴 A**（在不在做 RL 式的策略改进？）与**轴 B**（改进有没有写回参数？）。经典 RL 的信条是"通过改参数来改进策略"——两轴焊成一件事。JitRL 把它们撬开：保留 RL 的大脑（advantage-based 改进目标），扔掉 RL 惯用的身体（对权重求梯度），把学到的东西存进外部持久 memory、只在 logits 上瞬时生效。所以 [[online-learning]] 那条"改没改参数"的硬标准只在回答轴 B（结果存哪），从不是在说"这里没有 RL 计算"。这也接上一个更细的判据：判断学习的关键不只是"改没改参数"，而是"学到的知识存在哪"（见 [[online-learning]] 的存储位面 Claim）。
