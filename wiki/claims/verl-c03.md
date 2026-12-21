---
title: "agent-lightning 对 VERL 是架构锁定，而非简单依赖"
id: verl-c03
tags:
  - wiki
  - claim
---

### Claim: agent-lightning 对 VERL 是架构锁定，而非简单依赖
- **ID**：verl-c03
- **关于**：[[verl]]、[[agent-lightning]]
- **关于关系**：[[agent-lightning]] `uses` [[verl]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：Agent Lightning v1.0 README Trainer 'Runs verl and vLLM' https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> agent-lightning 不是"兼容 VERL"，而是"建立在 VERL 类架构的假设之上"，隐式依赖四项能力：多步 Agent→trajectory RL、工具调用→async rollout、高吞吐→分布式 rollout worker、RLVR/自动奖励→自定义 reward pipeline。这套"rollout abstraction + reward pipeline + actor/critic/rollout/reward worker 模型 + Ray runtime"正是 agent-lightning 的 Triplet 轨迹、reward span、store 控制平面在 RL 这一级能落地的前提。本质升维：在 Agent 时代强化学习不再是算法问题而是分布式系统问题，VERL 被选中是因为它解决"系统级 RL"的瓶颈。
