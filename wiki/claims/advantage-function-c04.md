---
title: "同一个 advantage 语言，多种实现空间——进梯度 vs 进 logits"
id: advantage-function-c04
tags:
  - wiki
  - claim
---

### Claim: 同一个 advantage 语言，多种实现空间——进梯度 vs 进 logits
- **ID**：advantage-function-c04
- **关于**：[[advantage-function]]
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]、[[2026-07-07-LifeSkill]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> advantage 估计有多种做法，它们共享"用带基线的相对信号做策略改进"这门语言，分野在 advantage 怎么估、以及往哪里作用：**PPO** 用 value/critic 或 GAE 估 advantage、进策略梯度改参数；**GRPO** 是 critic-less 变体，用同 prompt 多输出的组内平均 reward 当基线算 advantage、进梯度改参数；**JitRL** 用外部 memory 中相似轨迹的 kNN 蒙特卡洛平均估 $\hat Q-\hat V$（无 value network、非参数）、把 $\beta\tilde A$ 加到候选动作 logits 上、不改参数。三者共用 advantage，但 GRPO/PPO 的 advantage 进梯度、改权重，JitRL 的 advantage 进 logits、瞬时生效不改权重——"进梯度还是进 logits"是它们的真正分野。
