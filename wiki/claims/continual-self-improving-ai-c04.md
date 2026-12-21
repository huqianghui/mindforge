---
title: "SBP 用高熵训练目标提升跨文档关系建模"
id: continual-self-improving-ai-c04
tags:
  - wiki
  - claim
---

### Claim: SBP 用高熵训练目标提升跨文档关系建模
- **ID**：continual-self-improving-ai-c04
- **关于**：[[continual-self-improving-ai]]
- **来源**：[[2026-03-22-Continually-Self-Improving-AI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：SBP=Synthetic Bootstrapped Pretraining（Apple/Stanford，arXiv 2509.15248）：先找语义相似文档对，学条件分布 P(d2|d1)，再合成语料联合训练：https://arxiv.org/pdf/2509.15248

> **现行结论（2026-11-07 修订）**：全名称与机制『学习文档间关系并合成新语料』；『高熵目标/一对多』的措辞本轮摘要未见，需对照全文再保留
>
> 以下为原记录：
> 一个文档映射到多个相关文档，强制模型提炼共享抽象概念。
