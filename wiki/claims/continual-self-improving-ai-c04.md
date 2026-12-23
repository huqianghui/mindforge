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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-11-07｜支持｜[arxiv.org/pdf/2509.15248](https://arxiv.org/pdf/2509.15248)｜论文原文；阅读笔记见来源
  - 推断｜2026-04-13｜支持｜[[2026-03-22-Continually-Self-Improving-AI]]
- **复核**：2026-11-07 修订——依据：SBP=Synthetic Bootstrapped Pretraining（Apple/Stanford，arXiv 2509.15248）：先找语义相似文档对，学条件分布 P(d2|d1)，再合成语料联合训练：https://arxiv.org/pdf/2509.15248

> **现行结论（2026-11-07 修订）**：全名称与机制『学习文档间关系并合成新语料』；『高熵目标/一对多』的措辞本轮摘要未见，需对照全文再保留
>
> 以下为原记录：
> 一个文档映射到多个相关文档，强制模型提炼共享抽象概念。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9e7c81d3
