---
title: "Hybrid 交错堆叠——多数线性层省显存，少数全注意力层保召回"
id: hybrid-linear-attention-architecture-c03
tags:
  - wiki
  - claim
---

### Claim: Hybrid 交错堆叠——多数线性层省显存，少数全注意力层保召回
- **ID**：hybrid-linear-attention-architecture-c03
- **关于**：[[hybrid-linear-attention-architecture]]
- **来源**：[[线性注意力时代的推理架构系列01：Hybrid架构]]
- **首次出现**：2026-06-22
- **最近更新**：2026-06-22
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-22｜支持｜[[线性注意力时代的推理架构系列01：Hybrid架构]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Hybrid 交错堆叠

> 纯线性注意力召回差、纯全注意力长上下文显存爆炸，主流解法是交错堆叠。Qwen3-Next（2025-09，首个旗舰级 Hybrid）与 Qwen3.5（2026）都用 GDN : Gated Attention = 3:1（75% 线性 + 25% 全注意力）；NVIDIA Nemotron-H（Mamba-2 + Self-Attention + MLP，推理快至 3×）、Jamba、Falcon-H1/Zamba/Bamba 同属此类。动机：线性层把 KV cache 显存压成常数，少数全注意力层把精确召回找回来——长上下文下逼近全注意力质量却只花零头显存。Qwen3.5 还叠加 MoE（稀疏激活），是另一条正交优化轴，进一步增加缓存/状态管理难度。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 44b378a5
