---
title: "VERL（Volcano Engine RL）"
created: "2026-06-29"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - VERL
  - RL-infra
  - reinforcement-learning
  - rollout
  - framework
aliases:
  - "VERL"
  - "verl"
  - "Volcano Engine RL"
  - "HybridFlow"
related:
  - "[[distributed-training-parallelism]]"
  - "[[method-agnostic]]"
  - "[[prefix-caching]]"
  - "[[reinforcement-learning]]"
  - "[[slime-rl-framework]]"
---

# VERL（Volcano Engine RL）

## 摘要

VERL（`github.com/volcengine/verl`）是一套面向大规模 LLM 强化学习的**分布式基础设施系统**，而非训练脚本库。它由 ByteDance Seed Team 发起、以火山引擎（Volcano Engine）品牌开源，是论文 *HybridFlow: A Flexible and Efficient RLHF Framework* 的开源实现，近年成为国内外 RLHF / RL-for-LLM 社区使用最广的训练框架之一。

VERL 的设计目标可一句话概括：**让 GPU 利用率最大化，哪怕代价是工程复杂度上升。** 它是 [[agent-lightning]] `algorithm/` 槽位里负责 RL（三级阶梯最高级）的内置算法后端——agent-lightning 选 VERL 不是偏好，而是被 Agent RL"系统问题而非算法问题"的本质所决定。它与 [[slime-rl-framework]] 是同档（infra 级）RL 框架的两条架构路线。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[verl-c01]] VERL = Volcano Engine RL，ByteDance Seed Team 发起、HybridFlow 的开源实现（可用 · active）
- [[verl-c02]] 三大核心特征——HybridFlow 控制器、training/rollout 解耦、Ray 集群调度（可用 · active）
- [[verl-c04]] 最大瓶颈在 rollout 而非训练，理想态是 rollout/training overlap（可用 · active）
- [[verl-c05]] SFT 与 RL 是两个独立入口，RL 冷启动靠配置 `model.path` 而非自动 SFT（可用 · active）
- [[verl-c06]] verl 0.8.0 删除 `verl.workers.fsdp_workers`，agentlightning 0.3.1 须锁 verl ≤0.7.0——`uv sync --frozen` 保证"按锁装"不保证"能跑通"（已验证 · active）
- [[verl-c07]] 0.3.1 观察到的两条独立 LLM 通路在 v1.0 中改由 API Gateway 统一代理模型请求（已验证 · active）
- [[verl-c08]] verl 与 ms-swift/LLaMA-Factory 是"改权重"的两个量级——同名 GRPO 不同赛道，按训练规模选型（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-lightning-c06]] 0.3.1 内置算法只有 APO + VERL，SFT 走自定义算法扩展点（可用 · active）
- [[agent-lightning-c09]] 对 VERL 是架构锁定而非简单依赖——Agent RL 是系统问题（可用 · active）
- [[agent-lightning-c10]] 数据流飞轮在哲学上与 Slime 同构，反比所绑的 VERL 更近（可用 · active）
- [[rl-infra-framework-selection-c01]] 三框架是抽象层谱系而非替代关系——TRL 算法工具 / OpenRLHF 工程框架 / VERL 基础设施（待验证 · active）
- [[rl-infra-framework-selection-c02]] Agent RL 几乎必然选 VERL 类架构——被本质决定而非偏好（可用 · active）
- [[rl-infra-framework-selection-c03]] VERL→Slime 迁移取决于三个信号——规模/MoE、瓶颈定位、架构同构性（可用 · active）
- [[rl-infra-framework-selection-c04]] agent-lightning 与 rllm 在同为 verl 后端时训练内核一致，收敛稳定性的差异在算法配方层而非基础设施（可用 · active）

**说明本页关联的 Claim**

- [[agent-lightning]] `uses` 本页：[[agent-lightning-c06]]、[[agent-lightning-c09]]
- [[rl-infra-framework-selection]] `produces` 本页：[[rl-infra-framework-selection-c01]]、[[rl-infra-framework-selection-c02]]
- [[slime-rl-framework]] `contrasts` 本页：[[agent-lightning-c10]]、[[rl-infra-framework-selection-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-06-29：首次建页，从 agent-lightning 选型视角系统厘清 VERL 的命名出身、三大特征与架构锁定本质。
- 2026-06-29：补充 SFT/RL 双入口与 RL 冷启动配置机制（`model.path` 指向 SFT checkpoint、actor/ref 共享、最佳实践），回应"VERL 是否自动 SFT 冷启动"的疑问。
- 2026-07-03：从系列08 实战篇补两条 RL 落地 Claim——(a) verl 0.8.0 删 `fsdp_workers` 致 agentlightning 0.3.1 崩溃、须锁 0.7.0、frozen 保装不保跑；(b) 训练期两条 LLM 通路（外部 debug vs store 注入的内部 vLLM）解释"第3步通第4步连不上"。
- 2026-07-14：从 ms-swift 全景文补赛道对照 Claim——ms-swift/LLaMA-Factory（轻量微调一站式）与 verl（大规模 agentic RL infra）是"改权重"的两个量级，同名 GRPO 不同赛道，按训练规模与交互形态选型。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 3、长效 2

## 关联概念

- [[reinforcement-learning]] — `implements` VERL 是 LLM RL（PPO/GRPO/RLHF/RLVR）的工业级分布式实现
- [[distributed-training-parallelism]] — `uses` VERL 训练后端可在 FSDP / Megatron 间二选一，推理用 vLLM / SGLang
- [[prefix-caching]] — `uses` Server mode 下 rollout 用 vLLM/SGLang serving，受益于前缀缓存
- [[method-agnostic]] — `contrasts` VERL 在 RL 引擎内部实现"算法可插拔"，是 method-agnostic 同一原则在更低一层的表达（候选）

## 来源日记

- [[Agent-Lightning系列07：强化学习与VERL入门]] — VERL 命名出身、三大特征、TRL/OpenRLHF 对比、选型逻辑、标准架构数据流
- [[Slime与VERL架构对比]] — VERL 的 Controller+Workers 范式、Ray 底座、组件选型对比
- [[Agent-Lightning系列08：RL实战]] — calc_x 首跑 VERL 训练的真实断点：verl 0.8.0 fsdp_workers 缺失、版本锁定、两条 LLM 通路、GRPO 默认配置印证系列07
- [[ms-swift全景|ms-swift全景：魔搭一站式微调推理框架的命令体系、数据格式与同类框架对比]] — 轻量微调赛道对照：ms-swift/LLaMA-Factory vs verl 的量级分野与选型判据

## 修改记录

- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[verl]] `uses` [[distributed-training-parallelism]]｜—｜批准关系 [[verl]] `uses` [[distributed-training-parallelism]]：VERL 依赖分布式训练并行（2026-12-25 第三轮）｜校验 f3e441d8
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 verl `contrasts` method-agnostic｜—｜改为候选 [[verl]] `contrasts` [[method-agnostic]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 427f7e47
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[verl]] `implements` [[reinforcement-learning]]｜—｜批准关系 [[verl]] `implements` [[reinforcement-learning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 427f7e47
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 verl `uses` prefix-caching｜—｜改为候选 [[verl]] `uses` [[prefix-caching]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 601f8157
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜批准关系 verl `uses` prefix-caching｜—｜批准关系 [[verl]] `uses` [[prefix-caching]]：GRPO 类算法每个 prompt 采样多条，rollout 吞吐依赖推理引擎的前缀缓存（2026-12-28 /evolve-wiki 逐条确认）｜校验 427f7e47
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 verl `contrasts` slime-rl-framework｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 1805cebc
