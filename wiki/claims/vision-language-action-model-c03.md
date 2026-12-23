---
title: "FAST 证明离散路线的瓶颈在分词而非离散本身——离散/连续是分工不是替代"
id: vision-language-action-model-c03
tags:
  - wiki
  - claim
---

### Claim: FAST 证明离散路线的瓶颈在分词而非离散本身——离散/连续是分工不是替代
- **ID**：vision-language-action-model-c03
- **关于**：[[vision-language-action-model]]
- **来源**：[[VLA系列04：π0、FAST与Hi-Robot]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **最近核实**：2026-09-21
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-21｜支持｜[[VLA系列04：π0、FAST与Hi-Robot]]
  - 实验论文｜2026-09-21｜支持｜[FAST: Efficient Action Tokenization for VLA Models（arXiv 2501.09747）](https://arxiv.org/abs/2501.09747)｜论文原文

> 朴素离散化卡在逐维取整的分词上；FAST 用 DCT+BPE 频域压缩（系数缩放取整使不显著系数归零再 BPE），压缩后自回归训练快 5 倍、精度与流匹配相当——但推理延迟大 7 倍（2B 主干串行解码 30–60 token）。π0.5 把两条路线串联："离散 token 预训练 + 流匹配后训练"，各取所长。这修正了"structured output 在物理控制域不成立"的论断强度：离散可行，但代价在推理侧。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6ab2c67b
