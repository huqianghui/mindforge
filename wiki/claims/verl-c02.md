---
title: "三大核心特征——HybridFlow 控制器、training/rollout 解耦、Ray 集群调度"
id: verl-c02
tags:
  - wiki
  - claim
---

### Claim: 三大核心特征——HybridFlow 控制器、training/rollout 解耦、Ray 集群调度
- **ID**：verl-c02
- **关于**：[[verl]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/verl-project/verl](https://github.com/verl-project/verl)｜官方仓库
  - 官方文档｜2026-11-07｜支持｜[github.com/verl-project/verl/releases/tag/v0.8.0](https://github.com/verl-project/verl/releases/tag/v0.8.0)｜官方仓库
  - 推断｜2026-06-29｜支持｜[[Agent-Lightning系列07：强化学习与VERL入门]]
- **复核**：2026-11-07 确认——依据：依据：verl README 'verl/HybridFlow: A Flexible and Efficient RL Post-Training Framework' https://github.com/verl-project/verl；v0.8.0 引入统一 engine 抽象 https://github.com/verl-project/verl/releases/tag/v0.8.0 。Ray 调度未在本轮页面中逐字核到

> ① HybridFlow 控制器模型：中央 Driver 全流程调度 + 多个 Worker（actor / critic / rollout）并行执行，本质是"小型调度系统 + 一堆分布式 worker"；② training 与 rollout 解耦（核心竞争力）——Engine mode（默认，rollout 与 training 共存同集群、权重共享）与 Server mode（rollout 独立成服务、经 RPC 调用、训练推理彻底分离便于横向扩展）双模式；③ 基于 Ray 的集群级调度（FSDP/Megatron 训练 + vLLM 推理）。此外算法与执行引擎解耦——PPO/GRPO/RLHF/RLVR 皆为可插拔配置项，"让算法替换成为一个配置问题"，与 agent-lightning 上层的 method-agnostic 一脉相承。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 60fa55fa
