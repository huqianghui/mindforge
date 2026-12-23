---
title: "RL Agent 与 LLM Agent 是\"同一个词，两种实体\""
id: reinforcement-learning-c02
tags:
  - wiki
  - claim
---

### Claim: RL Agent 与 LLM Agent 是"同一个词，两种实体"
- **ID**：reinforcement-learning-c02
- **关于**：[[reinforcement-learning]]
- **来源**：[[2026-03-21-The-Bitter-Lesson]]
- **首次出现**：2026-03-21
- **最近更新**：2026-07-06
- **最近核实**：2026-03-21
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-03-21｜支持｜[[2026-03-21-The-Bitter-Lesson]]
  - 著作｜2026-03-21｜支持｜[The Bitter Lesson（Sutton）](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)｜原文
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 两者共享观察-决策-行动-反馈循环，但 RL Agent 通过梯度更新内化经验（权重变化），LLM Agent 依赖外部 Harness 提供知识和约束（无权重更新）。这解释了为什么 LLM Agent 需要如此庞大的 Harness——它是对缺失学习能力的工程补偿。**范围限定（2026-07-18 补）**：此区分特指经典/参数化 RL；梯度更新是 RL 式策略改进的**充分而非必要条件**——见本页 JitRL Claim（"经典 RL 把策略改进与参数更新焊死，JitRL 证明二者可拆开"）：JitRL 不改参数、只在外部 memory + advantage 上做非参数策略改进，仍是货真价实的 RL（广义策略迭代 GPI 的一个实例）。判据落在"学到的知识存哪"而非"改没改参数"，参见 [[online-learning]]。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、著作/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 84890327
