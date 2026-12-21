---
title: "advantage = 减掉状态基线后的「相对好坏」，与 reward/return 的绝对性相区分"
id: advantage-function-c01
tags:
  - wiki
  - claim
---

### Claim: advantage = 减掉状态基线后的「相对好坏」，与 reward/return 的绝对性相区分
- **ID**：advantage-function-c01
- **关于**：[[advantage-function]]
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 四个量要分清：reward $r_t$（环境/evaluator 给的原始标量，**绝对**——"这一步多好"）；return $G_t=\sum\gamma^{u-t}r_u$（从这步往后的累计折扣回报，**绝对**——"这动作之后总共流入多少 reward"）；value $V(s)$（状态期望回报，**基线**——"这个 state 平均能拿多少"）；advantage $A(s,a)=Q(s,a)-V(s)$（**相对**——"这动作比这个 state 的平均动作好多少"）。关键区别：reward/return 是绝对好坏，advantage 是减掉基线后的相对好坏。而 advantage 依赖一个 value 基线，value 基线正是 RL 的核心构造（Bellman/价值函数）——这就是为什么在 RL 之前的 harness 世界里根本没有"advantage 估计"这回事。
