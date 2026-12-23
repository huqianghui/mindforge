---
title: "「让算法替换成为配置问题」是同一原则在 infra 层的表达"
id: method-agnostic-c05
tags:
  - wiki
  - claim
---

### Claim: 「让算法替换成为配置问题」是同一原则在 infra 层的表达
- **ID**：method-agnostic-c05
- **关于**：[[method-agnostic]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06
- **最近更新**：2026-11-23
- **最近核实**：2026-11-23
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-29｜支持｜[[Agent-Lightning系列07：强化学习与VERL入门]]
- **复核**：2026-11-23 修订（来源更正）——依据：[[Agent-Lightning系列07：强化学习与VERL入门]] §2.1「VERL 的三个核心特征」原文"VERL 把算法与执行引擎解耦——PPO、GRPO、RLHF、RLVR 都是可插拔的配置项，其设计哲学是'让算法替换成为一个配置问题'。这与 agent-lightning 在更上层追求的 method-agnostic 一脉相承"，与本 Claim 逐句对得上；原来源标题在 git 历史中从未存在

> VERL 的算法与执行引擎解耦——PPO/GRPO/RLHF/RLVR 皆为可插拔配置项，"让算法替换成为一个配置问题"，与 agent-lightning 上层的 method-agnostic 一脉相承。区别是层次：agent-lightning 在 RL infra 之上做"换优化方法"，VERL 在 RL 引擎内部做"换 RL 算法"。同一个"解耦+插槽"形状在不同抽象层各出现一次。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 57b85998
