---
title: "推理基建判据跨域成立——VLA 的 prefill/decode 类比与视频 token 自回归的 KV cache 继承"
id: prefix-caching-c11
tags:
  - wiki
  - claim
---

### Claim: 推理基建判据跨域成立——VLA 的 prefill/decode 类比与视频 token 自回归的 KV cache 继承
- **ID**：prefix-caching-c11
- **关于**：[[prefix-caching]]、[[vision-language-action-model]]
- **来源**：[[VLA系列02：扩散与Transformer的分工]]、[[世界模型系列05：像素路线与Cosmos]]
- **首次出现**：2026-09-17
- **最近更新**：2026-09-25
- **置信度**：0.65
- **状态**：active

> VLA 架构里 VLM 骨干只做一次 prefill 当编码器（一次编码+十步去噪），"decode 慢"的根源同为显存带宽——与 speculative decoding 的加速动机一致；Cosmos 双轨的离散 token 自回归轨天然继承 LLM 全套推理基建（KV cache、投机解码），这正是 tokenizer 选离散的核心收益之一（连续潜变量扩散轨则拿画质上限）。缓存与解码经济学的判据在动作、视频两个新模态域复现。
