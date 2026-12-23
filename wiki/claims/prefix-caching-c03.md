---
title: "Hybrid 难点在同时管两套异构缓存，对齐策略牺牲短请求命中"
id: prefix-caching-c03
tags:
  - wiki
  - claim
---

### Claim: Hybrid 难点在同时管两套异构缓存，对齐策略牺牲短请求命中
- **ID**：prefix-caching-c03
- **关于**：[[prefix-caching]]
- **来源**：[[线性注意力时代的推理架构系列02：Prefix-Caching]]
- **首次出现**：2026-06-22
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-06-22｜支持｜[[线性注意力时代的推理架构系列02：Prefix-Caching]]
  - 第三方文章｜2026-06-22｜支持｜[vLLM issue #43587](https://github.com/vllm-project/vllm/issues/43587)
  - 第三方文章｜2026-06-22｜支持｜[vLLM issue #36493](https://github.com/vllm-project/vllm/issues/36493)
  - 第三方文章｜2026-11-07｜支持｜[vLLM issue #52897](https://github.com/vllm-project/vllm/issues/52897)｜复核时核对：默认 align 模式，短前缀命中 0
- **复核**：2026-11-07 确认——依据：依据：vLLM issue #51250 / #52897：hybrid 模型默认 align 模式，对齐检查点边界，短前缀命中 0 https://github.com/vllm-project/vllm/issues/52897

> Hybrid 模型里全注意力层和线性层交错存在，做 prefix caching 必须**同时**维护两套缓存：全注意力层的 token 级 KV 块（可逐 token 共享）+ 线性层的 chunk 级状态快照（只能在对齐边界复用）。两套缓存的粒度、生命周期、淘汰策略都不同；更麻烦的是为了对齐，框架往往把 attention 的 block size 强行对齐到线性层的 chunk/page 大小——vLLM 因此把 block size 对齐到 528 tokens，**短请求直接落不到任何可复用边界、命中率归零**。这就是纯 Transformer 的 Qwen3 缓存正常、Hybrid 的 Qwen3.5 命中极低的根因：不是 bug，是架构迁移的必然代价。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、第三方文章/支持、第三方文章/支持、第三方文章/支持｜等级 （无）→待验证；置信度 0.9→0.5｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 4ec26fd6
