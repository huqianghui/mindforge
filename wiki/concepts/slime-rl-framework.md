---
title: "Slime（数据流式 RL 框架）"
created: "2026-06-29"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - slime
  - RL-infra
  - reinforcement-learning
  - dataflow
  - framework
aliases:
  - "Slime"
  - "slime"
  - "数据流 RL 框架"
related:
  - "[[agent-lightning]]"
  - "[[distributed-training-parallelism]]"
  - "[[prefix-caching]]"
  - "[[reinforcement-learning]]"
  - "[[verl]]"
---

# Slime（数据流式 RL 框架）

## 摘要

Slime 是一个面向大语言模型后训练的强化学习框架，由清华 THUDM（GLM 模型团队）开发，核心目标是 **RL Scaling**——让 RL 在大规模、多轮 Agent 场景下跑得又快又稳。它与 [[verl]] 同档（infra 级），可理解为 VERL 的另一种架构路线：**VERL 是"调度系统"，Slime 是"数据流系统"。**

Slime 的核心哲学是一句话：**训练（training）与采样（rollout）彻底解耦，用一个 Data Buffer 把二者连接成数据流。** 其设计本质是对 VERL 这类框架"系统化过度"的反思——不把系统拆成 trainer + rollout service + agent framework 三套并存（易陷 glue 代码地狱），而是统一成一个数据流系统。它与 [[agent-lightning]] 的 store 飞轮哲学高度同构。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[slime-rl-framework-c01]] 核心哲学是训练与采样彻底解耦、用 Data Buffer 连成数据流闭环（可用 · active）
- [[slime-rl-framework-c02]] 技术选型 = Megatron（训练）+ SGLang（推理）+ Ray（轻量调度）（可用 · active）
- [[slime-rl-framework-c03]] 适合 MoE/超大模型与高吞吐 Agent RL，不适合已在 HF/vLLM 体系或需多 backend 的团队（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-lightning-c10]] 数据流飞轮在哲学上与 Slime 同构，反比所绑的 VERL 更近（可用 · active）
- [[rl-infra-framework-selection-c03]] VERL→Slime 迁移取决于三个信号——规模/MoE、瓶颈定位、架构同构性（可用 · active）

**说明本页关联的 Claim**

- [[agent-lightning]] `contrasts` 本页：[[agent-lightning-c10]]
- [[rl-infra-framework-selection]] `produces` 本页：[[rl-infra-framework-selection-c03]]
- 本页 `contrasts` [[verl]]：[[agent-lightning-c10]]、[[rl-infra-framework-selection-c03]]
- 本页 `uses` [[distributed-training-parallelism]]：[[slime-rl-framework-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-06-29：首次建页，从 Slime vs VERL 深度对比视角厘清其数据流哲学、Megatron+SGLang 强绑定与适用边界。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 3

## 关联概念

- [[verl]] — `contrasts` 同档 RL 框架两条路线：Slime 数据流系统（Training-Buffer-Rollout）vs VERL 调度系统（Controller+Workers）
- [[reinforcement-learning]] — `implements` Slime 是面向 RL Scaling 的大模型 RL 工业实现
- [[distributed-training-parallelism]] — `uses` 强绑定 Megatron（TP/PP/EP/MoE）做训练后端
- [[prefix-caching]] — `uses` rollout 强绑定 SGLang，倚重其 RadixAttention 前缀复用

## 来源日记

- [[Slime与VERL架构对比]] — Slime 定位/哲学/选型/动机、Slime vs VERL 架构级对比、迁移决策
- [[Agent-Lightning系列07：强化学习与VERL入门]] — §六把 Slime 列为 VERL 主要替代品

## 修改记录

- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[slime-rl-framework]] `implements` [[reinforcement-learning]]｜—｜批准关系 [[slime-rl-framework]] `implements` [[reinforcement-learning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef55a11c
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 slime-rl-framework `uses` prefix-caching｜—｜改为候选 [[slime-rl-framework]] `uses` [[prefix-caching]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 cd2b47ac
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜批准关系 slime-rl-framework `uses` prefix-caching｜—｜批准关系 [[slime-rl-framework]] `uses` [[prefix-caching]]：rollout 绑定 SGLang 的前缀复用，工具依赖成立（2026-12-28 /evolve-wiki 逐条确认）｜校验 ef55a11c
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 slime-rl-framework `contrasts` agent-lightning｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 df20577b
