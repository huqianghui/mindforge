---
title: "FSDP 是 PyTorch 官方内置，Megatron 是外部项目；适用规模接力而非优劣"
id: distributed-training-parallelism-c04
tags:
  - wiki
  - claim
---

### Claim: FSDP 是 PyTorch 官方内置，Megatron 是外部项目；适用规模接力而非优劣
- **ID**：distributed-training-parallelism-c04
- **关于**：[[distributed-training-parallelism]]
- **来源**：[[Slime与VERL架构对比]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-29｜支持｜[[Slime与VERL架构对比]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：FSDP Megatron

> FSDP 来自 `torch.distributed.fsdp`（`FSDP(model)` 即可），无独立 repo；DDP 同为 PyTorch 官方；Megatron（NVIDIA，手动 TP/PP/EP）与 DeepSpeed（ZeRO/显存优化）是外部项目。Megatron = TP + PP + DP + MoE，面向 100B+/超大 MoE/极致吞吐（DeepSeek-V3/R1、GLM、Qwen3 MoE 等都依赖 Megatron 类体系）。二者同处训练层但哲学迥异：FSDP 自动参数分片、抽象高、易用、≤70B；Megatron 手动模型并行、控制细、性能高、100B+。类比：FSDP 像 Python 标准库（官方自带开箱即用），Megatron 像高性能第三方框架。它们是适用规模的接力——FSDP 覆盖"单卡放得下一层"的中段，Megatron 接管"单层都放不下"的顶端。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 834a003c
