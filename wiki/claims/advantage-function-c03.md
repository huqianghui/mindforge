---
title: "用不用 advantage 是 Harness 与 RL 的分水岭——reward 用法光谱"
id: advantage-function-c03
tags:
  - wiki
  - claim
---

### Claim: 用不用 advantage 是 Harness 与 RL 的分水岭——reward 用法光谱
- **ID**：advantage-function-c03
- **关于**：[[advantage-function]]、[[agent-harness]]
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

> Harness（memory/RAG/reflection）只用 reward/结果——绝对信号、不减基线（"这条轨迹成功了，记下来"）；RL（PPO/GRPO）用 advantage——减基线，只推高"比局部平均更好"的动作。把方法排进"reward 怎么用"的光谱正好看清位置：**RAFT（reward 只当接受/拒绝的过滤阈值，无基线，选完即弃）< RWR（reward 当软权重）< JitRL / PPO / GRPO（用带基线的 advantage）**——越往右 reward 越走进决策/梯度核心。判断一个方法"是不是在做 RL 机器"的一个技术命门就是看它算不算 $Q-V$：算 advantage 的站 PPO 那边，只用 reward 结果的站 harness 这边。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4d4c46d3
