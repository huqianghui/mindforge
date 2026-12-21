---
title: "动作输出从离散 token 转向连续动作头的四个原因——精度平滑性、频率延迟、多峰分布（最本质）、维度间耦合；主流系统仍是分层的"
id: vision-language-action-model-c01
tags:
  - wiki
  - claim
---

### Claim: 动作输出从离散 token 转向连续动作头的四个原因——精度平滑性、频率延迟、多峰分布（最本质）、维度间耦合；主流系统仍是分层的
- **ID**：vision-language-action-model-c01
- **关于**：[[vision-language-action-model]]
- **来源**：[[VLA系列01：输出架构演进]]
- **首次出现**：2026-09-17
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> Computer use 与机器人控制的输出分界：低频秒级/高频 10–50Hz、离散命令/连续控制信号（本身就是执行）、答案通常唯一/常常多解（多峰）、容错高/毫米级偏差即失败、可重试/不可撤销。两者不对立——主流 VLA 是分层的：高层任务规划（VLM 做任务分解，低频离散决策，完全可用 structured output）+ 低层动作策略（连续动作头译成高频控制信号）；planner/executor 结构依然成立，只是 executor 从确定性代码换成概率性控制模型。
