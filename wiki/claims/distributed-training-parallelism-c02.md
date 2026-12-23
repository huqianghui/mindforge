---
title: "FSDP 逐层 all-gather + 释放，故\"拼回全参数\"也不 OOM"
id: distributed-training-parallelism-c02
tags:
  - wiki
  - claim
---

### Claim: FSDP 逐层 all-gather + 释放，故"拼回全参数"也不 OOM
- **ID**：distributed-training-parallelism-c02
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
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：FSDP all-gather

> FSDP 不是一次性拼回整个模型，而是逐层（layer by layer）"拼—算—丢"：每层 all-gather 凑齐该层完整参数→forward→立即 release 只留分片。例：60GB 模型、单层峰值 2GB、单卡 16GB——一次性拼全需 60GB 必 OOM，而 FSDP 任一时刻只拼当前层（峰值 2GB）+ 长期分片，16GB 卡能跑。本质是"通信换显存/时间换空间"：代价是每层多一次 all-gather，收益是单卡不必长期持有完整模型。"每张卡做完整计算"指在时间上顺序走完所有层，而非某瞬间攥着整个模型。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 00fae0b8
