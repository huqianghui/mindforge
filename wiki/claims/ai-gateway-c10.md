---
title: "网关自身开销在往 Rust 核心迁——LiteLLM 只把格式转换、流式分块、token 计数这类纯数据处理放进 Rust，网络 I/O、鉴权、日志留在 Python，每请求网关开销从约 7.5ms 降到约 0.05ms"
id: ai-gateway-c10
tags:
  - wiki
  - claim
---

### Claim: 网关自身开销在往 Rust 核心迁——LiteLLM 只把格式转换、流式分块、token 计数这类纯数据处理放进 Rust，网络 I/O、鉴权、日志留在 Python，每请求网关开销从约 7.5ms 降到约 0.05ms
- **ID**：ai-gateway-c10
- **关于**：[[ai-gateway]]
- **来源**：[[Rust学习系列01：从JVM视角理解所有权]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-18
- **置信度**：0.7
- **状态**：active
- **证据类型**：官方基准

> 数字来自 LiteLLM 官方博客的基准，未自测。拆分方式本身值得注意：迁的是 CPU 密集、无副作用的那一段，带 I/O 和策略的部分不动，所以迁移不改变网关的授权与计量语义。对 agent runtime 而言，网关开销原本就远小于授权决策点（系列 04 实测授权 p50 约 105ms），这条影响的是高并发下网关本身的 CPU 成本，而不是单次请求延迟的大头。外部来源：[Migrating LiteLLM to Rust](https://docs.litellm.ai/blog/litellm-rust-launch)。
