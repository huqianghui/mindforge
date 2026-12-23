---
title: "2026 年中 SGLang 在 hybrid 推理上更稳，vLLM 已追上基础能力"
id: hybrid-inference-framework-selection-c02
tags:
  - wiki
  - claim
---

### Claim: 2026 年中 SGLang 在 hybrid 推理上更稳，vLLM 已追上基础能力
- **ID**：hybrid-inference-framework-selection-c02
- **关于**：[[hybrid-inference-framework-selection]]、[[llm-serving]]
- **来源**：[[SGLang与vLLM的基因之争]]
- **首次出现**：2026-06-22
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-07｜支持｜[github.com/vllm-project/vllm/issues/26201](https://github.com/vllm-project/vllm/issues/26201)
  - 推断｜2026-06-22｜支持｜[[SGLang与vLLM的基因之争]]
- **复核**：2026-11-07 降级——依据：依据：vLLM 近期持续补齐 hybrid 前缀缓存（issue 26201 跟踪项、文档 Hybrid Mamba 章节、PR 42554），先发优势窗口在收窄 https://github.com/vllm-project/vllm/issues/26201

> **原论断**：SGLang 领先是设计基因（prefix-centric）而非团队速度
>
> **修订说明（2026-11-07 降级）**：原文自己已说明“不是永久护城河、选型要带日期”，这一点正确；但“vLLM 要补课”已部分兑现，建议把结论改成“2026 年中 SGLang 在 hybrid 上更稳，vLLM 已追上基础能力”。
>
> 以下为原记录：
> vLLM = token-centric（PagedAttention，为 attention-only 吞吐而生，隐含 state = KV cache）；SGLang = prefix-centric（RadixAttention，把 KV cache 组织成基数树，从 2024 年初核心命题就是跨请求共享前缀）。纯 Transformer 时代两者还能正面竞争吞吐；Hybrid 把 `state` 从 `KV` 扩成 `KV + 循环状态`，恰好踩在两套基因的分野上。MambaRadixCache 的本质 = 把前缀树从 KV 维度延伸到 request-state 维度（KV → tree node，SSM state → 绑定 request lifecycle），SGLang 顺手扩展、vLLM 要补课。这是先发优势 + 时间窗口，不是永久护城河——选型要带日期（2026 上半年 SGLang 更稳）。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 669dd43d
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 SGLang 领先是设计基因（prefix-centric）而非团队速度→2026 年中 SGLang 在 hybrid 推理上更稳，vLLM 已追上基…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 9a2de7fb
