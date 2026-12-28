---
title: "多模态请求把图像放在最前，会让前缀缓存命中率大幅下降"
id: prefix-caching-c04
tags:
  - wiki
  - claim
---

### Claim: 多模态请求把图像放在最前，会让前缀缓存命中率大幅下降
- **ID**：prefix-caching-c04
- **关于**：[[prefix-caching]]
- **来源**：[[线性注意力时代的推理架构系列02：Prefix-Caching]]
- **首次出现**：2026-06-22
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-06-22｜支持｜[[线性注意力时代的推理架构系列02：Prefix-Caching]]
  - 第三方文章｜2026-06-22｜支持｜[HuggingFace 论坛：多模态 prefix caching 讨论](https://discuss.huggingface.co/t/multimodal-prefix-caching-with-qwen3-vl/170849)
  - 实验论文｜2026-06-22｜旁证｜[Qwen2-VL 论文 arXiv:2409.12191](https://arxiv.org/abs/2409.12191)｜只支撑动态分辨率一点；待确认是否读过全文
  - 官方文档｜2026-12-28｜限定｜[vLLM Automatic Prefix Caching 设计](https://docs.vllm.ai/en/stable/design/prefix_caching.html)｜块哈希含多模态输入哈希，相同图像可命中；图像放最前且各请求不同才会让前缀从图像区起就分叉
  - 官方文档｜2026-12-28｜限定｜[vllm-project/vllm#43587](https://github.com/vllm-project/vllm/issues/43587)｜Hybrid+多模态增量请求 0 命中是实现问题，0.29.0 起部分修复，issue 仍开着
- **复核**：2026-12-28 修订——依据：[vLLM Automatic Prefix Caching 设计](https://docs.vllm.ai/en/stable/design/prefix_caching.html)、[vllm-project/vllm#43587](https://github.com/vllm-project/vllm/issues/43587)

> **原论断**：多模态"图像在前"是独立叠加的命中率杀手
>
> **修订说明（2026-12-28 修订）**：原来说"图像在前是独立叠加的杀手，叠加 Hybrid 命中率趋近 0、图像 KV 不能跨请求复用"；现在官方文档显示相同图像可按哈希复用，Hybrid 叠加的 0 命中是实现缺陷且已部分修复，所以改成条件性的"大幅下降"。
>
> 以下为原记录：
>
> 视觉语言模型（Qwen-VL 家族）再加一层问题：图像 token 被 `<|vision_start|>…<|vision_end|>` 包裹、按惯例置于用户消息最前。于是不同请求的图像各不相同 → 序列从图像区第一个 token 起就分叉；能共享的只剩 system prompt 那一小段文本前缀；图像之后即便文字相同也因前缀已分叉而无法复用。注意：Qwen2-VL 起采用**动态分辨率**，单图视觉 token 数不是固定 576，而是 4~16384 随分辨率变化——数字会变，但"图像在前 + 各请求不同"的结构事实不变。对 Qwen3.5-VL，"图像在前"（多模态杀手）和"Hybrid 架构"（架构杀手）是两个独立但叠加的杀手，两者叠加时命中率可以低到接近 0（vLLM 在 Mamba-Attention 混合架构上的多模态增量请求曾出现此情况，0.29.0 起部分修复，issue 仍开着）。图像并非不能复用：vLLM 把图像哈希纳入块哈希，相同图像在相同位置可以命中；真正的限制是"图像在前且各请求图像不同"使前缀从图像区起就分叉，以及用 transformers 逐次 generate 时 mRoPE 要对整段重算。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、第三方文章/支持、实验论文/旁证｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 7792b1e6
- 2026-12-28 16:48｜/revalidate｜论断 多模态"图像在前"是独立叠加的命中率杀手→多模态请求把图像放在最前，会让前缀缓存命中率大幅下降；最近更新 2026-06-22→2026-12-28；复核 2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Note…→2026-12-28 修订——依据：[vLLM Automatic Prefi…；新增证据 官方文档/限定、官方文档/限定；引文改写｜状态 stale→active｜修订：结构事实（图像在前、各请求图像不同则前缀从图像区起分叉）仍成立，但正文两处绝对化说法被官方文档推翻：vLLM 的前缀缓存把图像哈希纳入块哈希，相同图像可以命中；"图像 KV 不能跨请求复用"不成立；Hybrid + 多模态的 0 命中是 vLLM 的实现缺陷（#43587），在 0.29.0 上已部分修复，并非"自然趋近 0"。｜校验 0c378648
