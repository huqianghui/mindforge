---
title: "判别世界模型看三要素——Representation、action-conditioned Prediction、Planning；与 RL 共享 MDP 词汇表但学的函数不同（π(a|s) vs P(s'|s,a)）"
id: world-model-c02
tags:
  - wiki
  - claim
---

### Claim: 判别世界模型看三要素——Representation、action-conditioned Prediction、Planning；与 RL 共享 MDP 词汇表但学的函数不同（π(a|s) vs P(s'|s,a)）
- **ID**：world-model-c02
- **关于**：[[world-model]]
- **来源**：[[世界模型系列03：世界模型与强化学习的边界]]
- **首次出现**：2026-09-19
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-19｜支持｜[[世界模型系列03：世界模型与强化学习的边界]]

> 传感器构成、端到端与否、生不生成视频、有没有显式状态变量，都不在判别标准里。与 RL 的交叉是双向且有三档深度：reward 浅则推理时给想象轨迹打分（MPC/CEM，不训练任何东西）、中则在想象里训练 actor-critic（Dreamer，世界模型自带 reward 头）、深则直接定义模型训练目标（MuZero value equivalence，模型被 reward/value"雕刻"出来）。不变的分界线：预测误差训练"世界怎么变"，reward 训练"什么算好"。案例：特斯拉 FSD 是光谱问题非判断题——高度端到端视觉 driving policy + 强世界表征，缺的一环证据是显式 action-conditioned dynamics 学习与 rollout；"每天 500 万公里"喂的是数据引擎，喂 policy 还是 dynamics 才是归类问题所在（基于公开材料推断，非官方确认）。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8b2366f1
