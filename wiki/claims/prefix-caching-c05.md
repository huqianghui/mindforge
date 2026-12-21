---
title: "speculative decoding 与 prefix caching 在 Hybrid 上争用同一套状态存档能力"
id: prefix-caching-c05
tags:
  - wiki
  - claim
---

### Claim: speculative decoding 与 prefix caching 在 Hybrid 上争用同一套状态存档能力
- **ID**：prefix-caching-c05
- **关于**：[[prefix-caching]]
- **来源**：[[2026-06-22-周一]]
- **首次出现**：2026-06-22
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：vLLM issue #55766（Qwen3.5/3.8 hybrid，prefix 命中后配合 MTP/ngram 投机解码出现 NaN logits，align 模式）https://github.com/vllm-project/vllm/issues/55766

> 社区实测（Qwen3.6-27B + vLLM nightly）：**关掉 speculative decoding 后 prefix cache 命中恢复**——命中 0 时优先试这一招。冲突根源不是 prefill/decode 阶段之争，而是 Hybrid 状态管理瓶颈：① 推测解码的"验证"本质是 decode 期的一次小 prefill，要推进 Mamba/GDN 循环状态，碰到和 prefix caching 同一套机器；② 两者都要线性层状态的细粒度存档/回滚（prefix caching 在前缀边界存档、spec decoding 在候选被拒时回滚），而循环状态原地更新、只能 chunk 边界 checkpoint，这能力本就稀缺却被同时争用；③ 推测解码让每步推进的 token 数变长且可变，打乱 prefix-cache 块的对齐边界（叠加在 vLLM 528-token block 对齐之上）→ 任何前缀块都匹配不上 → 命中恒 0。落地顺序：查日志确认 → 显式开 `--enable-prefix-caching` → 关掉 speculative decoding → 仍不行换 SGLang（MambaRadixCache）→ 或小规模退用 llama.cpp。
