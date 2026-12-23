---
title: "同名 TP/PP 在推理与训练是两回事——推理只 forward，训练带 backward+梯度+optimizer"
id: distributed-training-parallelism-c05
tags:
  - wiki
  - claim
---

### Claim: 同名 TP/PP 在推理与训练是两回事——推理只 forward，训练带 backward+梯度+optimizer
- **ID**：distributed-training-parallelism-c05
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
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：推理 TP/PP 训练 TP/PP

> 推理系统（vLLM/SGLang）的 TP/PP 不需反向传播、不同步梯度、无 optimizer，故可轻量高吞吐（推理本质 `输入→forward→输出`）；训练系统（Megatron）的 TP/PP 还要 backward 梯度、all-reduce、1F1B 交错调度、bubble 优化、activation 传递、optimizer state/梯度累积/checkpoint，是完整分布式计算系统、复杂度高一个数量级（训练本质 `forward→loss→backward→gradient→optimizer`）。由此引出常踩的坑："既然 vLLM 都支持 TP 是不是就不需要 Megatron 了？"——错。vLLM 只解决"模型怎么跑（推理）"，Megatron 才解决"模型怎么学（训练）"，只用 vLLM 无法训练（没 optimizer/backward）。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 37d46e3c
