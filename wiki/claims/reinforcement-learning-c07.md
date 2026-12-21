---
title: "广义策略迭代（GPI）是 RL 的中轴——策略评估 + 策略改进交替迭代"
id: reinforcement-learning-c07
tags:
  - wiki
  - claim
---

### Claim: 广义策略迭代（GPI）是 RL 的中轴——策略评估 + 策略改进交替迭代
- **ID**：reinforcement-learning-c07
- **关于**：[[reinforcement-learning]]
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 广义策略迭代（Generalized Policy Iteration, GPI）是 Sutton & Barto 那本书的中轴：任何 RL 方法都可拆成两步交替——**策略评估**（估计当前策略的 $V/Q$）+ **策略改进**（依 $Q$ 让策略更贪心），反复迭代直到收敛。绝大多数 RL 算法都是 GPI 的某种实例，差别只在"评估怎么做、改进怎么做、在哪个空间迭代"。JitRL 就是教科书级的 GPI，只是搬到推理期、且非参数：策略评估 = memory 上 kNN 的蒙特卡洛回报平均（非参数 MC policy evaluation），策略改进 = $z'=z+\beta\hat A$（KL 正则的改进步），迭代 = memory 越攒越准策略持续改进。所以它是"以 LLM logits 作为 base-policy 先验的、非参数（近乎 tabular）的强化学习"。
