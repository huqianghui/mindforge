---
title: "技术选型 = Megatron（训练）+ SGLang（推理）+ Ray（轻量调度）"
id: slime-rl-framework-c02
tags:
  - wiki
  - claim
---

### Claim: 技术选型 = Megatron（训练）+ SGLang（推理）+ Ray（轻量调度）
- **ID**：slime-rl-framework-c02
- **关于**：[[slime-rl-framework]]、[[distributed-training-parallelism]]
- **关于关系**：[[slime-rl-framework]] `uses` [[distributed-training-parallelism]]
- **来源**：[[Slime与VERL架构对比]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-07｜支持｜[hermes-agent.nousresearch.com/docs/user-guide/skil](https://hermes-agent.nousresearch.com/docs/user-guide/skills/optional/mlops/mlops-slime)
  - 官方文档｜2026-11-07｜支持｜[github.com/THUDM/slime](https://github.com/THUDM/slime)｜官方仓库
  - 推断｜2026-06-29｜支持｜[[Slime与VERL架构对比]]
- **复核**：2026-11-07 确认——依据：依据：THUDM/slime README：Megatron 参数直通、SGLang 参数加 --sglang- 前缀；Hermes 技能页列 ray 依赖 https://hermes-agent.nousresearch.com/docs/user-guide/skills/optional/mlops/mlops-slime ；https://github.com/THUDM/slime

> Slime 的组件选型相当 opinionated（强约束）：训练后端只用 Megatron（支持 TP/PP/EP/MoE，超大模型能力强）；rollout 后端只选 SGLang 一个（看重高吞吐、continuous batching、prefix caching、routing）——这与 VERL 支持 vLLM/SGLang 多 backend 形成鲜明对比，是关键差异点；调度仅用 Ray 的 actor + placement group 做轻量粘合，而非重型中心调度系统。本质是**强制 server-based rollout 架构**——既是简洁来源，也是约束来源。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0e05638d
- 2026-12-25 14:23｜/edge-claims｜关于 slime-rl-framework→slime-rl-framework、distributed-training…；关于关系 （无）→slime-rl-framework `uses` distributed-t…｜不变｜边 Claim 归位：Megatron 训练 + SGLang 推理 + Ray 调度（2026-12-25 第三轮，用户确认准则）｜校验 6b442dfe
