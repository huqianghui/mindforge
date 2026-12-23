---
title: "简洁约束仅适用于 ~7.7% 的 inverse scaling 问题"
id: brevity-constraints-c02
tags:
  - wiki
  - claim
---

### Claim: 简洁约束仅适用于 ~7.7% 的 inverse scaling 问题
- **ID**：brevity-constraints-c02
- **关于**：[[brevity-constraints]]
- **来源**：[[2026-04-29-简洁约束逆转模型性能层级]]
- **首次出现**：2026-04-29
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-12-13｜支持｜[Brevity Constraints Reverse Performance Hierarchies in Language Models（arXiv 2604.00025 全文）](https://arxiv.org/abs/2604.00025)｜论文原文；阅读笔记见来源
  - 推断｜2026-04-29｜支持｜[[2026-04-29-简洁约束逆转模型性能层级]]
  - 实验论文｜2026-12-13｜支持｜[Brevity Constraints Reverse Performance Hierarchies（arXiv 2604.00025）](https://arxiv.org/abs/2604.00025)｜论文原文
- **复核**：2026-12-13 确认——依据：[Brevity Constraints Reverse Performance Hierarchies in Language Models（arXiv 2604.00025 全文）](https://arxiv.org/abs/2604.00025) §4.1：non-discriminative 27.1%（402/1,485）、normal scaling 48.1%（715/1,485）、inverse scaling 7.7%（115/1,485）；因果干预实验只在这 115 题上做，§5.3 建议“identify problem types prone to overthinking and apply brevity constraints selectively”；Direct 条件两类模型准确率都下降，作者据此认为“some reasoning is beneficial”

> 论文将问题分为 non-discriminative（27.1%）、normal scaling（48.1%）、inverse scaling（7.7%），准确率提升仅在 inverse scaling 问题上显著。对需要深度推理的任务，简洁约束可能严重损害性能。

## 修改记录

- 2026-12-23 13:06｜迁移（第 9 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 537fbeaa
