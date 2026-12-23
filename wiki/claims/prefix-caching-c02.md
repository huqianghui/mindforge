---
title: "线性注意力的循环状态破坏 prefix caching 的三条假设"
id: prefix-caching-c02
tags:
  - wiki
  - claim
---

### Claim: 线性注意力的循环状态破坏 prefix caching 的三条假设
- **ID**：prefix-caching-c02
- **关于**：[[prefix-caching]]
- **来源**：[[线性注意力时代的推理架构系列02：Prefix-Caching]]
- **首次出现**：2026-06-22
- **最近更新**：2026-06-22
- **最近核实**：2026-06-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-22｜支持｜[[线性注意力时代的推理架构系列02：Prefix-Caching]]
  - 官方文档｜2026-06-22｜支持｜[PyTorch Blog: Hybrid Models Meet SGLang](https://pytorch.org/blog/hybrid-models-meet-sglang-more-than-full-attention/)｜SGLang 团队的实现说明，三个障碍出自此文
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：线性注意力 循环状态 prefix caching

> 线性注意力/SSM 层维护的不是 token 级 KV，而是固定大小的循环状态，带来三个结构性障碍（参考 PyTorch 博客 Hybrid Models Meet SGLang）：①**原地更新**——`S_t = f(S_{t-1}, x_t)` 是覆盖式更新，旧值被吃掉，无法回滚到第 k 个 token 的状态，而前缀复用本质要求"能定位到某前缀位置的状态"；②**体积大**——缓存一个前缀要存完整的 d_k×d_v 状态矩阵而非单 token 的 (K,V) 向量，单位前缀成本高一个量级；③**全有或全无**——前向 kernel 按 chunk 计算，只能在完整 chunk 边界 checkpoint，前缀长度不对齐到 chunk 边界就一点都复用不了。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 dbddc786
