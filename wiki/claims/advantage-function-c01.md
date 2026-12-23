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
- **最近核实**：2026-07-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-07｜支持｜[[2026-07-06-CL-RL全景与JitRL]]
  - 实验论文｜2026-07-07｜支持｜[Just-In-Time Reinforcement Learning（arXiv 2601.18510）](https://arxiv.org/html/2601.18510v3)｜论文原文；阅读笔记见来源
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 四个量要分清：reward $r_t$（环境/evaluator 给的原始标量，**绝对**——"这一步多好"）；return $G_t=\sum\gamma^{u-t}r_u$（从这步往后的累计折扣回报，**绝对**——"这动作之后总共流入多少 reward"）；value $V(s)$（状态期望回报，**基线**——"这个 state 平均能拿多少"）；advantage $A(s,a)=Q(s,a)-V(s)$（**相对**——"这动作比这个 state 的平均动作好多少"）。关键区别：reward/return 是绝对好坏，advantage 是减掉基线后的相对好坏。而 advantage 依赖一个 value 基线，value 基线正是 RL 的核心构造（Bellman/价值函数）——这就是为什么在 RL 之前的 harness 世界里根本没有"advantage 估计"这回事。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9c9c2e3a
