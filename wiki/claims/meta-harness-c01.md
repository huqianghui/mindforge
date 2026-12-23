---
title: "Meta-Harness 给出了比业界主流更精确的 Harness 定义"
id: meta-harness-c01
tags:
  - wiki
  - claim
---

### Claim: Meta-Harness 给出了比业界主流更精确的 Harness 定义
- **ID**：meta-harness-c01
- **关于**：[[meta-harness]]、[[agent-harness]]、[[harness-engineering]]
- **关于关系**：[[meta-harness]] `extends` [[agent-harness]]
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **最近核实**：2026-04-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-16｜支持｜[[2026-04-16-Meta-Harness]]
  - 实验论文｜2026-04-16｜支持｜[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)｜论文原文；论文阅读笔记见来源
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 业界主流（LangChain）定义 Harness 为"模型之外的一切"，边界过于宽泛。Meta-Harness 论文将其精确聚焦为"the code that determines what to store, retrieve, and show to the model"——即控制模型输入输出信息流的那层代码。这个区分在工程实践中至关重要，因为 Meta-Harness 优化的恰恰是这个信息管道。

> 2026-12-23 合并重复 Claim：harness-engineering-c08 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 01e11108
- 2026-12-23 11:45｜Claude Code（合并重复）｜关于 meta-harness、agent-harness→meta-harness、agent-harness、ha…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 6f00d725
- 2026-12-23 22:12｜人工（用户裁决，Claude Code 执行）｜关于关系 agent-harness `extends` meta-harness→meta-harness `extends` agent-harness｜不变｜关于关系随边改向：meta-harness extends agent-harness｜校验 eb9a1431
