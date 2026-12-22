---
title: "三类架构的本质差异在\"记忆怎么存\""
id: hybrid-linear-attention-architecture-c01
tags:
  - wiki
  - claim
---

### Claim: 三类架构的本质差异在"记忆怎么存"
- **ID**：hybrid-linear-attention-architecture-c01
- **关于**：[[hybrid-linear-attention-architecture]]
- **来源**：[[线性注意力时代的推理架构系列01：Hybrid架构]]
- **首次出现**：2026-06-22
- **最近更新**：2026-06-22
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Hybrid 线性注意力 记忆

> Transformer（全注意力）= 随序列线性增长的 KV cache，每 token 留一对 (K,V)，prefill 后只读、可按 token 粒度共享；prefill O(n²)、decode 每步 O(n)。Mamba/SSM = 固定大小的循环状态矩阵 S（d_k×d_v），流式更新，prefill O(n)、decode O(1)/步，长上下文显存远低但精确召回（大海捞针）弱于全注意力。一句话：Transformer 用"无限增长的精确记忆"换算力，Mamba 用"固定大小的压缩记忆"换显存。
