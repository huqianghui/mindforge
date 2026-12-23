---
title: "Qwen3.5 短前缀缓存命中近零是架构迁移的副作用，不是 bug"
id: hybrid-linear-attention-architecture-c04
tags:
  - wiki
  - claim
---

### Claim: Qwen3.5 短前缀缓存命中近零是架构迁移的副作用，不是 bug
- **ID**：hybrid-linear-attention-architecture-c04
- **关于**：[[hybrid-linear-attention-architecture]]、[[prefix-caching]]
- **关于关系**：[[hybrid-linear-attention-architecture]] `constrains` [[prefix-caching]]
- **来源**：[[线性注意力时代的推理架构系列01：Hybrid架构]]
- **首次出现**：2026-06-22
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-07｜支持｜[github.com/vllm-project/vllm/issues/51250（Qwen3.5](https://github.com/vllm-project/vllm/issues/51250（Qwen3.5)
  - 推断｜2026-06-22｜支持｜[[线性注意力时代的推理架构系列01：Hybrid架构]]
- **复核**：2026-11-07 修订——依据：依据：vLLM issue #51250 https://github.com/vllm-project/vllm/issues/51250（Qwen3.5 不支持 mamba prefix caching，回退 align 模式，短/共享前缀命中近 0，长前缀跨块边界可高命中）

> **修订说明（2026-11-07 修订）**：'命中率归零'改为：align 模式下短前缀命中近 0、长前缀可高命中，取决于块边界；'架构限制而非 bug'的结论保留
>
> 以下为原记录：
> 真实客户问题：多模态场景 Qwen3 prefix cache 命中正常，升级 Qwen3.5 后命中率长期为 0（vLLM issue #43587、#36493）。容易误归因到"多模态图像在前导致无公共前缀"——这对但不完整：Qwen3.5 即使纯文本命中率也极低。真正分水岭是架构从纯 Transformer 变成 GDN + Gated Attention 的 Hybrid——prefix caching 这套为 token 级 KV 设计的机制遇到循环状态就失效。详见 [[prefix-caching]]。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4f37bd08
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 d1874a89
