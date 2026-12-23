---
title: "LLM RL 的四种形态——PPO/GRPO/RLHF/RLVR，最终都收敛到 rollout↔training 交替"
id: reinforcement-learning-c04
tags:
  - wiki
  - claim
---

### Claim: LLM RL 的四种形态——PPO/GRPO/RLHF/RLVR，最终都收敛到 rollout↔training 交替
- **ID**：reinforcement-learning-c04
- **关于**：[[reinforcement-learning]]、[[rlvr]]
- **关于关系**：[[rlvr]] `is-a` [[reinforcement-learning]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-29｜支持｜[[Agent-Lightning系列07：强化学习与VERL入门]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 大模型语境下 RL 主要四种形态：PPO（actor+critic 两套网络，RLHF 标准内核）、GRPO（组内相对优势替代独立 critic、省显存，近年主流）、RLHF（奖励来自人类偏好训练的奖励模型）、RLVR（奖励来自可自动验证规则如数学答案/代码通过测试，无需奖励模型，Agent 场景最常用）。算法层差异最终都收敛到同一工程结构：生成数据（rollout）与更新模型（training）两阶段交替。与 SFT 的本质分野：SFT 模仿正样本、便宜稳定但受限于已有能力；RL 用试错探索换更高上界，代价是最贵、最不稳。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9580e54f
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 rlvr `part-of` reinforcement-learning→rlvr `is-a` reinforcement-learning｜不变｜关系类型按用户裁决改写：rlvr part-of reinforcement-learning｜校验 6b664cdd
