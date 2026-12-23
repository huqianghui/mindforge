---
title: "APO ≠ beam search——是「文本梯度 + beam search」的完整方法"
id: automatic-prompt-optimization-c01
tags:
  - wiki
  - claim
---

### Claim: APO ≠ beam search——是「文本梯度 + beam search」的完整方法
- **ID**：automatic-prompt-optimization-c01
- **关于**：[[automatic-prompt-optimization]]
- **来源**：[[Agent-Lightning系列04补充：APO算法深解]]
- **首次出现**：2026-06-25
- **最近更新**：2026-06-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-25｜支持｜[[Agent-Lightning系列04补充：APO算法深解]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：APO beam search

> 把 APO 等同于 beam search 是层级错位，等于把"梯度下降训练"等同于"Adam 优化器"。APO（Automatic Prompt Optimization）是完整优化方法，含两个本质不同的子机制：① **怎么产生更好候选**——靠文本梯度（Critic 诊断 + Editor 改写），这是生成机制；② **怎么在候选里挑、管理搜索过程**——靠 beam search（维护固定大小候选集，每轮扩展、打分、剪枝），这是搜索策略。beam search 本身不知道"prompt 怎么变好"，只负责"在已生成候选里按分数保留 top-k、决定下一轮从谁出发"。一句话：APO = 文本梯度（生成方向）+ beam search（搜索管理）。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.9→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f2bf80f7
