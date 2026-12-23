---
title: "LifeSkill「理论在线、工程离线」——真在线学习的部署形态是异步/延迟"
id: online-learning-c07
tags:
  - wiki
  - claim
---

### Claim: LifeSkill「理论在线、工程离线」——真在线学习的部署形态是异步/延迟
- **ID**：online-learning-c07
- **关于**：[[online-learning]]
- **来源**：[[2026-07-07-LifeSkill]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **最近核实**：2026-07-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-07｜支持｜[[2026-07-07-LifeSkill]]
  - 实验论文｜2026-07-07｜支持｜[Learning While Acting（LifeSkill，arXiv 2606.04815）](https://arxiv.org/abs/2606.04815)｜论文原文
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> LifeSkill 是本页定义的"真在线学习"（部署后真改权重）里少见的一个实例，但它暴露了这类方法的工程真相：**理论上满足 online learning 定义（数据 streaming、test-time 更新、逐步改参数），工程上基本不可能真在线**。它的核心循环"失败 → 生成 K 个 skill → 每个 rollout N 次 → verifier 评分 → 训 skill extractor → 再训 policy"本质是一个被 test-time 触发的小型 offline RL 训练循环，成本量级 $O(K\times N\times\text{LLM}+\text{2 次训练})$：latency 爆炸（不能让用户等 rollout+训练）、compute 不可持续、且不满足 real-time CL 三要求（更新慢、无防遗忘、依赖 batch）。准确定位是"test-time triggered offline training loop"——不是 learn *while* acting，而是 learn *after* acting, in mini-batches。所以真在线学习（改参数那一侧）现实的部署形态只能是**异步/延迟在线学习**：fast path 执行 + 异步后台训练 + 周期性热更新，即"不能 real-time CL，只能 offline CL with online data"。这给本页三个致命问题（不稳定/不可控/灾难性遗忘）补了第四个工程约束：**适应延迟**——改参数这次适应能不能塞进部署的延迟预算。这根"适应延迟"轴正好分开 JitRL（不改参数、即时在线）与 LifeSkill（改参数、只能延迟离线），也指向最优架构 hybrid：短期适应用 JitRL（前台改 logits），长期沉淀用 LifeSkill（后台改权重），JitRL 的 memory 顺便当 LifeSkill 的训练数据源。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 47bd3c50
