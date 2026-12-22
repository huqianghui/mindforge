---
title: "prefix caching 成立的两条隐含假设"
id: prefix-caching-c01
tags:
  - wiki
  - claim
---

### Claim: prefix caching 成立的两条隐含假设
- **ID**：prefix-caching-c01
- **关于**：[[prefix-caching]]
- **来源**：[[线性注意力时代的推理架构系列02：Prefix-Caching]]
- **首次出现**：2026-06-22
- **最近更新**：2026-06-22
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：prefix caching 假设

> prefix caching 的前提是多条请求开头若干 token 完全相同，这段公共前缀的 KV 只需算一次、结果供所有请求共享，省掉重复 prefill。它成立的隐含假设有两条：① 缓存单位是**按 token 粒度**的 (K,V)；② 这些 KV 块 prefill 后**只读、可任意共享**。纯 Transformer 完美满足这两条——这正是它能跨请求复用前缀的原因。
