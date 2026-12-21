---
title: "Agent RL 几乎必然选 VERL 类架构——被本质决定而非偏好"
id: rl-infra-framework-selection-c02
tags:
  - wiki
  - claim
---

### Claim: Agent RL 几乎必然选 VERL 类架构——被本质决定而非偏好
- **ID**：rl-infra-framework-selection-c02
- **关于**：[[rl-infra-framework-selection]]、[[verl]]
- **关于关系**：[[rl-infra-framework-selection]] `produces` [[verl]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-12-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 确认——依据：[microsoft/agent-lightning README（v1.0.4，2026-12-09）](https://github.com/microsoft/agent-lightning)：“Trainer: Runs `verl` and vLLM”，安装步骤 `scripts/setup_verl.sh 0.8.0`，rollout 由独立的 Rollout Controller 在本地或 Kubernetes Job 里跑；main 上算法目录只剩 `agentlightning/verl/`，APO 已移除——VERL 锁定在 v1.0 更强。“rollout 占 80~90% 时间”为原文归纳，本轮未找到官方数字

> Agent RL 的四个特征（多轮、有状态、异步、依赖外部环境）把瓶颈从算法迁到基础设施：rollout 是最重环节（占 80~90% 时间），若像 TRL 嵌在训练循环里则训练/rollout GPU 互相空转、无法 scale。必须 training-rollout 解耦（VERL 的 Server mode：rollout 独立成 worker、vLLM serving、异步批处理）。agent-lightning 对 VERL 是架构锁定——不是「兼容 VERL」而是「建立在 VERL 类架构假设之上」，隐式依赖 trajectory RL + async rollout + 分布式 rollout worker + 自定义 reward pipeline 四项能力。替换 VERL 等于替换一个分布式系统，替代成本远高于使用成本。
