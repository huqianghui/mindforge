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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-06-22｜支持｜[r/LocalLLaMA：vLLM prefix caching cannot be used with Qwen 3.5](https://www.reddit.com/r/LocalLLaMA/comments/1rplb3r/vllm_prefix_caching_cannot_be_used_with_qwen_35/)｜单个用户报告：关掉投机解码后命中恢复
  - 第三方文章｜2026-11-07｜支持｜[vLLM issue #55766](https://github.com/vllm-project/vllm/issues/55766)｜复核时核对
  - 推断｜2026-06-22｜支持｜[[2026-06-22-周一]]｜冲突机制三点是作者分析
- **复核**：2026-11-07 确认——依据：依据：vLLM issue #55766（Qwen3.5/3.8 hybrid，prefix 命中后配合 MTP/ngram 投机解码出现 NaN logits，align 模式）https://github.com/vllm-project/vllm/issues/55766

> 社区实测（Qwen3.6-27B + vLLM nightly）：**关掉 speculative decoding 后 prefix cache 命中恢复**——命中 0 时优先试这一招。冲突根源不是 prefill/decode 阶段之争，而是 Hybrid 状态管理瓶颈：① 推测解码的"验证"本质是 decode 期的一次小 prefill，要推进 Mamba/GDN 循环状态，碰到和 prefix caching 同一套机器；② 两者都要线性层状态的细粒度存档/回滚（prefix caching 在前缀边界存档、spec decoding 在候选被拒时回滚），而循环状态原地更新、只能 chunk 边界 checkpoint，这能力本就稀缺却被同时争用；③ 推测解码让每步推进的 token 数变长且可变，打乱 prefix-cache 块的对齐边界（叠加在 vLLM 528-token block 对齐之上）→ 任何前缀块都匹配不上 → 命中恒 0。落地顺序：查日志确认 → 显式开 `--enable-prefix-caching` → 关掉 speculative decoding → 仍不行换 SGLang（MambaRadixCache）→ 或小规模退用 llama.cpp。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、第三方文章/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 f19b8d9f
