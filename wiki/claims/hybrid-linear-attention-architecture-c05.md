---
title: "Hybrid 路线进入商用兑现期——Qwen GDN+QSA 3:1 与 GLM 线性+稀疏+IndexPool 双实现同构；内核级读数 ≠ 端到端读数"
id: hybrid-linear-attention-architecture-c05
tags:
  - wiki
  - claim
---

### Claim: Hybrid 路线进入商用兑现期——Qwen GDN+QSA 3:1 与 GLM 线性+稀疏+IndexPool 双实现同构；内核级读数 ≠ 端到端读数
- **ID**：hybrid-linear-attention-architecture-c05
- **关于**：[[hybrid-linear-attention-architecture]]
- **来源**：[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
- **首次出现**：2026-08-31
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-07｜支持｜[github.com/vllm-project/vllm/issues/55766](https://github.com/vllm-project/vllm/issues/55766)
  - 第三方文章｜2026-11-07｜支持｜[local-ai-zone.github.io/blog/flash-tier-ai-models-](https://local-ai-zone.github.io/blog/flash-tier-ai-models-comparative-analysis.html)
  - 第三方文章｜2026-11-07｜支持｜[regolo.ai/deepseek-v4-flash-vs-qwen3-8-flash-next-](https://regolo.ai/deepseek-v4-flash-vs-qwen3-8-flash-next-vs…)
  - 推断｜2026-08-31｜支持｜[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
- **复核**：2026-11-07 确认——依据：依据：Qwen3.8 为 GDN+attention 混合（vLLM issue #55766 https://github.com/vllm-project/vllm/issues/55766）；Flash 三款对比与定价 https://local-ai-zone.github.io/blog/flash-tier-ai-models-comparative-analysis.html 与 https://regolo.ai/deepseek-v4-flash-vs-qwen3-8-flash-next-vs…

> 2026-08-26 同日发布的两款 Flash 模型把 Hybrid 架构推进到"降价武器"阶段：**Qwen3.8-Flash-Next** 每四层一周期（三层 GDN + 一层 Qwen Sparse Attention——轻量索引器把历史序列压成 micro-block 四倍压缩、块级筛相关性、注意力 token 预算约 2048）；**GLM-5.3-Flash** 线性注意力管局部连续 + 稀疏注意力管全局检索 + IndexPool 加权池化压索引 key。两家独立收敛到"多数线性层 + 少数稀疏全局层"，续证交错堆叠主线。读数口径警示：Qwen 官方"1M 上下文 Prefill 快 7.6×/Decode 快 4.9×"是**注意力模块的内核级加速，不代表完整 API 请求同比例快**（还有 MoE、输出层、通信、调度）；GLM"注意力计算量 1/3.01、KV Cache 1/4.44"同为组件级读数，且官方承认 KV Cache 仍大于 Kimi-K3 / DeepSeek-V4-Flash。混合注意力最大的商业价值不是单次请求便宜几分钱，而是**让长时间运行的 Agent 不至于在后半程成本失控**。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、第三方文章/支持、第三方文章/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 bca5d78c
