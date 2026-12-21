---
title: "EntiGraph 用极小源语料实现接近 RAG 的性能"
id: continual-self-improving-ai-c02
tags:
  - wiki
  - claim
---

### Claim: EntiGraph 用极小源语料实现接近 RAG 的性能
- **ID**：continual-self-improving-ai-c02
- **关于**：[[continual-self-improving-ai]]
- **来源**：[[2026-03-22-Continually-Self-Improving-AI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-12-13 确认——依据：[Synthetic continued pretraining（arXiv 2409.07431 全文）](https://arxiv.org/abs/2409.07431)：“we use a corpus that is 10,000× smaller than the smallest modern corpus for domain-adaptive CPT”（1.3M tokens）；§5 小节标题“EntiGraph continued pretraining alone approaches RAG performance”，455M 合成 token 拿到源文档在推理时可见情形下 80% 的准确率提升，且与 RAG 互补

> 通过实体-关系合成语料 + 持续预训练，源语料可比传统 CPT 小约 10,000 倍。
