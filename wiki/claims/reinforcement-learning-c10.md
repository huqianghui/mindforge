---
title: "世界模型概念在 RL 中成型——model-based/model-free 之分、交叉的三档深度、L2→L4 数据飞轮裂缝"
id: reinforcement-learning-c10
tags:
  - wiki
  - claim
---

### Claim: 世界模型概念在 RL 中成型——model-based/model-free 之分、交叉的三档深度、L2→L4 数据飞轮裂缝
- **ID**：reinforcement-learning-c10
- **关于**：[[reinforcement-learning]]、[[world-model]]
- **关于关系**：[[reinforcement-learning]] `contrasts` [[world-model]]
- **来源**：[[世界模型系列01：世界模型不是一种架构]]、[[世界模型系列03：世界模型与强化学习的边界]]、[[落地实践系列02：自动驾驶与世界模型]]、[[VLA系列05：π0.5与实时分块]]
- **首次出现**：2026-09-17
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-17｜支持｜[[世界模型系列01：世界模型不是一种架构]]
  - 推断｜2026-09-17｜支持｜[[世界模型系列03：世界模型与强化学习的边界]]
  - 推断｜2026-09-17｜支持｜[[落地实践系列02：自动驾驶与世界模型]]
  - 推断｜2026-09-17｜支持｜[[VLA系列05：π0.5与实时分块]]

> 世界模型最早在 RL 里成型（Ha & Schmidhuber 2018、Dreamer 系列）：用学出来的"可微分环境代理"替代真实环境训练策略，省掉昂贵交互。与 RL 共享 MDP 词汇表但学不同函数：RL 学 π(a|s)（怎么得高分），世界模型学 P(s'|s,a)（世界怎么变）；model-free RL 从头到尾不学世界模型。交叉三档深度：reward 浅则推理时给想象轨迹打分（MPC/CEM，不训练任何东西）、中则在想象里训练 actor-critic（Dreamer，模型自带 reward 头）、深则由 reward/value 直接定义模型训练目标（MuZero value equivalence）；不变分界：预测误差训练"世界怎么变"、reward 训练"什么算好"。产业侧：L2→L4 数据飞轮的裂缝——L2 量产数据学的是 human driving distribution 而非"我该怎么开"，必须插入 World Model+Simulation+RL 环节（驾驶数据天然自带 observation→action→consequence 三元组，是 action-conditioned 模型的理想形态）。真机侧：π0.6/π*0.6 的 RECAP 转向真机经验 RL，与软件 Agent 的 APO→SFT→RL 阶梯平行（先模仿/监督做扎实再上强化信号；其"从经验学习"含人工纠正+离线迭代，非部署中实时更新）。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 bf40521b
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 reinforcement-learning `contrasts` worl…→reinforcement-learning `contrasts` worl…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 0143d202
