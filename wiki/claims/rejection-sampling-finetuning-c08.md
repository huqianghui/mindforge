---
title: "对已后训练的强模型仍适用，但受自蒸馏天花板约束（pass@k）"
id: rejection-sampling-finetuning-c08
tags:
  - wiki
  - claim
---

### Claim: 对已后训练的强模型仍适用，但受自蒸馏天花板约束（pass@k）
- **ID**：rejection-sampling-finetuning-c08
- **关于**：[[rejection-sampling-finetuning]]
- **来源**：[[2026-06-28-RAFT拒绝采样微调]]
- **首次出现**：2026-06-28
- **最近更新**：2026-06-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-28｜支持｜[[2026-06-28-RAFT拒绝采样微调]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：自蒸馏天花板 pass@k

> 对已重度后训练的 GPT/Llama/Qwen，RAFT 从"首次对齐"降级为"任务特化 + 自我提升的一道工序"。唯一硬条件是 **pass@k>0**（模型得偶尔做对），强模型 pass@k 更高 → 可收割的正确轨迹更多。天花板 = 基座 pass@k：训练数据全来自模型自产正确轨迹，只能放大已会的、教不会全新能力，模型越强 headroom 越小；同时要警惕在自产同质数据上反复训导致的**多样性塌缩**（RAFT 论文专门盯 distinct/unique/msttr 多样性指标）。社区现状：以"rejection sampling fine-tuning（RFT）"之名成了现代后训练标准组件——Llama 2/3 RLHF 含这一步、DeepSeek-R1 在 RL 训完后专门加一道 rejection sampling 自我精炼、Qwen3 多阶段后训练也用。定位是"便宜、稳定的第一档，上 RL 之前先榨一轮"。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1a8acd73
