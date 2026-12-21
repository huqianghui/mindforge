---
title: "Evaluator 与 Reward Function 的三层区别是两本账分家的理论根基"
id: reward-design-three-inputs-c04
tags:
  - wiki
  - claim
---

### Claim: Evaluator 与 Reward Function 的三层区别是两本账分家的理论根基
- **ID**：reward-design-three-inputs-c04
- **关于**：[[reward-design-three-inputs]]
- **来源**：[[从Evaluator到Reward-Function]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 reward/judge（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> Evaluator 与 Reward Function 有三层区别：① 职责——评价质量出报表 vs 提供训练信号驱动更新；② 输入——干净的 QA 对 vs 完整轨迹（含中间步骤、延迟、成本）；③ 输出——富结构（分维度分数 + 理由）vs 单标量（喂优化器）。两本账分家（验收分 vs 优化 reward）之所以成立，正因为两本账对应链路上两个不同节点——本就不该是同一个函数。分家不是工程折衷，是概念层的必然。
