---
title: "SGLang 领先是设计基因（prefix-centric）而非团队速度"
id: hybrid-inference-framework-selection-c02
tags:
  - wiki
  - claim
---

### Claim: SGLang 领先是设计基因（prefix-centric）而非团队速度
- **ID**：hybrid-inference-framework-selection-c02
- **关于**：[[hybrid-inference-framework-selection]]、[[llm-serving]]
- **来源**：[[SGLang与vLLM的基因之争]]
- **首次出现**：2026-06-22
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：vLLM 近期持续补齐 hybrid 前缀缓存（issue 26201 跟踪项、文档 Hybrid Mamba 章节、PR 42554），先发优势窗口在收窄 https://github.com/vllm-project/vllm/issues/26201

> **现行结论（2026-11-07 降级）**：原文自己已说明“不是永久护城河、选型要带日期”，这一点正确；但“vLLM 要补课”已部分兑现，建议把结论改成“2026 年中 SGLang 在 hybrid 上更稳，vLLM 已追上基础能力”。
>
> 以下为原记录：
> vLLM = token-centric（PagedAttention，为 attention-only 吞吐而生，隐含 state = KV cache）；SGLang = prefix-centric（RadixAttention，把 KV cache 组织成基数树，从 2024 年初核心命题就是跨请求共享前缀）。纯 Transformer 时代两者还能正面竞争吞吐；Hybrid 把 `state` 从 `KV` 扩成 `KV + 循环状态`，恰好踩在两套基因的分野上。MambaRadixCache 的本质 = 把前缀树从 KV 维度延伸到 request-state 维度（KV → tree node，SSM state → 绑定 request lifecycle），SGLang 顺手扩展、vLLM 要补课。这是先发优势 + 时间窗口，不是永久护城河——选型要带日期（2026 上半年 SGLang 更稳）。
