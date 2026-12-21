---
title: "技术选型 = Megatron（训练）+ SGLang（推理）+ Ray（轻量调度）"
id: slime-rl-framework-c02
tags:
  - wiki
  - claim
---

### Claim: 技术选型 = Megatron（训练）+ SGLang（推理）+ Ray（轻量调度）
- **ID**：slime-rl-framework-c02
- **关于**：[[slime-rl-framework]]
- **来源**：[[Slime与VERL架构对比]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：THUDM/slime README：Megatron 参数直通、SGLang 参数加 --sglang- 前缀；Hermes 技能页列 ray 依赖 https://hermes-agent.nousresearch.com/docs/user-guide/skills/optional/mlops/mlops-slime ；https://github.com/THUDM/slime

> Slime 的组件选型相当 opinionated（强约束）：训练后端只用 Megatron（支持 TP/PP/EP/MoE，超大模型能力强）；rollout 后端只选 SGLang 一个（看重高吞吐、continuous batching、prefix caching、routing）——这与 VERL 支持 vLLM/SGLang 多 backend 形成鲜明对比，是关键差异点；调度仅用 Ray 的 actor + placement group 做轻量粘合，而非重型中心调度系统。本质是**强制 server-based rollout 架构**——既是简洁来源，也是约束来源。
