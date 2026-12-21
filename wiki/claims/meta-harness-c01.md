---
title: "Meta-Harness 给出了比业界主流更精确的 Harness 定义"
id: meta-harness-c01
tags:
  - wiki
  - claim
---

### Claim: Meta-Harness 给出了比业界主流更精确的 Harness 定义
- **ID**：meta-harness-c01
- **关于**：[[meta-harness]]、[[agent-harness]]
- **关于关系**：[[agent-harness]] `extends` [[meta-harness]]
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 业界主流（LangChain）定义 Harness 为"模型之外的一切"，边界过于宽泛。Meta-Harness 论文将其精确聚焦为"the code that determines what to store, retrieve, and show to the model"——即控制模型输入输出信息流的那层代码。这个区分在工程实践中至关重要，因为 Meta-Harness 优化的恰恰是这个信息管道。
