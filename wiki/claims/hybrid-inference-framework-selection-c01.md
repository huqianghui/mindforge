---
title: "框架按部署规模选型——llama.cpp/SGLang/vLLM 三档"
id: hybrid-inference-framework-selection-c01
tags:
  - wiki
  - claim
---

### Claim: 框架按部署规模选型——llama.cpp/SGLang/vLLM 三档
- **ID**：hybrid-inference-framework-selection-c01
- **关于**：[[hybrid-inference-framework-selection]]、[[llm-serving]]
- **关于关系**：[[hybrid-inference-framework-selection]] `belongs-to` [[llm-serving]]
- **来源**：[[2026-06-22-周一]]
- **首次出现**：2026-06-22
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-06-22｜支持｜[[2026-06-22-周一]]
  - 官方文档｜2026-11-07｜支持｜[github.com/vllm-project/vllm/blob/main/docs/featur](https://github.com/vllm-project/vllm/blob/main/docs/features/automatic_prefix_caching.md)｜官方仓库
  - 第三方文章｜2026-11-07｜支持｜[github.com/vllm-project/vllm/issues/45238](https://github.com/vllm-project/vllm/issues/45238)
  - 第三方文章｜2026-11-07｜支持｜[github.com/vllm-project/vllm/issues/26201](https://github.com/vllm-project/vllm/issues/26201)
- **复核**：2026-11-07 修订——依据：依据：vLLM 文档 automatic_prefix_caching 的 Hybrid Mamba 章节 https://github.com/vllm-project/vllm/blob/main/docs/features/automatic_prefix_caching.md ；vLLM issue 45238 https://github.com/vllm-project/vllm/issues/45238 ；跟踪 issue 26201 https://github.com/vllm-project/vllm/issues/26201

> **修订说明（2026-11-07 修订）**：方向仍成立，但“命中率 0 时关掉推测解码救场”已过时：vLLM 已有 align 模式混合模型前缀缓存，并新增 --enable-mamba-shared-prefix-checkpoint 与 Marconi 式准入策略，MTP 与 align 模式兼容也在合入。vLLM 在 hybrid 上仍有命中率缺陷（issue 45238），“生产高并发首选 SGLang”暂时保留，但“MambaRadixCache 是唯一专门设计”要改成“当前最成熟”。
>
> 以下为原记录：
> 单机/个人/低并发 → llama.cpp（slot 续接够用，部署省心，但无法跨并发共享）；生产/高并发/多模态 → SGLang（MambaRadixCache 是当前唯一为 Hybrid 跨请求复用专门设计的方案）；vLLM 居中——命中率 0 时"关掉推测解码"救场。落地顺序：查日志 `Prefix cache hit rate:` 定基线 → vLLM 显式 `--enable-prefix-caching` + 关 MTP 推测解码再测 → 仍为 0 上 SGLang 按 cookbook 部署 → 压测并发 × 命中率/TTFT/吞吐。收益预期：只省 system prompt 的 prefill，占比 ≈ `prompt token /(prompt + 图片 token)`，prompt 越长收益越大。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持、第三方文章/支持、第三方文章/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8c7a2038
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 08688b36
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜关于关系 hybrid-inference-framework-selection `p…→hybrid-inference-framework-selection `b…｜不变｜关于关系随边改为 belongs-to｜校验 7d2b1fea
