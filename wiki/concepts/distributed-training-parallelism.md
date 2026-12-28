---
title: "分布式训练并行（TP/PP/DP/FSDP/Megatron）"
created: "2026-06-29"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - distributed-training
  - tensor-parallel
  - pipeline-parallel
  - FSDP
  - Megatron
  - PyTorch
aliases:
  - "分布式训练并行"
  - "模型并行"
  - "FSDP"
  - "Megatron"
  - "Tensor Parallelism"
  - "Pipeline Parallelism"
related:
  - "[[hybrid-linear-attention-architecture]]"
  - "[[prefix-caching]]"
  - "[[reinforcement-learning]]"
---

# 分布式训练并行（TP/PP/DP/FSDP/Megatron）

## 摘要

分布式训练并行是"当一个模型大到单卡/单机放不下时如何拆开高效训练"的一组策略与系统实现。它是 RL infra（[[verl]] / [[slime-rl-framework]]）脚下的**训练后端层**，也是读懂"为什么 vLLM 有 TP 还需要 Megatron""为什么 PyTorch 本身分布式却还要 FSDP"等高频困惑的钥匙。

核心认知是一条垂直分层：硬件（GPU/NCCL）→ PyTorch（autograd + `torch.distributed` 基础通信原语）→ FSDP / Megatron（建在其上的分布式训练策略）→ RL 框架（VERL / Slime）。**"分布式"不是一个功能，而是一整套系统设计；PyTorch 只是基础，FSDP / Megatron 才是把这套系统真正跑起来的工程实现。**

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[distributed-training-parallelism-c01]] FSDP 切的是"存储"，TP/PP 切的是"计算"——这是数据并行与模型并行的分野（待验证 · active）
- [[distributed-training-parallelism-c02]] FSDP 逐层 all-gather + 释放，故"拼回全参数"也不 OOM（待验证 · active）
- [[distributed-training-parallelism-c03]] FSDP 多卡是"提效的副本"，TP/PP 多卡是"否则算不了的协作"（待验证 · active）
- [[distributed-training-parallelism-c04]] FSDP 是 PyTorch 官方内置，Megatron 是外部项目；适用规模接力而非优劣（待验证 · active）
- [[distributed-training-parallelism-c05]] 同名 TP/PP 在推理与训练是两回事——推理只 forward，训练带 backward+梯度+optimizer（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[slime-rl-framework-c02]] 技术选型 = Megatron（训练）+ SGLang（推理）+ Ray（轻量调度）（可用 · active）

**说明本页关联的 Claim**

- [[slime-rl-framework]] `uses` 本页：[[slime-rl-framework-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-06-29：首次建页，整合 Slime vs VERL 栈分层中关于 FSDP/Megatron/PyTorch/推理-训练并行的辨析。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5

## 关联概念

- [[rl-infra-framework-selection]] — `constrains` 训练后端 FSDP / Megatron 的适用规模直接决定 VERL 与 Slime 的取舍边界

## 来源日记

- [[Slime与VERL架构对比]] — §三栈分层（Ray/Megatron/FSDP/PyTorch/推理-训练并行）、§3.4 FSDP 深度机制

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 distributed-training-parallelism `constrains` rl-infra-framework-selection｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 455c5cf7
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 distributed-training-parallelism `contrasts` prefix-caching｜—｜退役关系 [[distributed-training-parallelism]] `contrasts` [[prefix-caching]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 85bcd35d
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 distributed-training-parallelism `grounds` reinforcement-learning｜—｜改为候选 [[distributed-training-parallelism]] `grounds` [[reinforcement-learning]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c2a169f4
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 distributed-training-parallelism `uses` hybrid-linear-attention-architecture｜—｜退役关系 [[distributed-training-parallelism]] `uses` [[hybrid-linear-attention-architecture]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 15dfe05c
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜去掉候选 distributed-training-parallelism `grounds` reinforcement-learning｜—｜退役 [[distributed-training-parallelism]] `grounds` [[reinforcement-learning]]：并行是工程前提不是理论根基，层面不同；与 RL 的联系已由 verl / slime-rl-framework uses distributed-training-parallelism 表达（2026-12-28 /evolve-wiki 逐条确认）｜校验 e6728b4c
