---
title: "分数当\"筛子\"不当\"梯度\"——这才是 SkillOpt 与 RL 的真正分野"
id: skillopt-c03
tags:
  - wiki
  - claim
---

### Claim: 分数当"筛子"不当"梯度"——这才是 SkillOpt 与 RL 的真正分野
- **ID**：skillopt-c03
- **关于**：[[skillopt]]、[[rejection-sampling-finetuning]]
- **关于关系**：[[skillopt]] `contrasts` [[rejection-sampling-finetuning]]
- **来源**：[[2026-07-01-SkillOpt]]
- **首次出现**：2026-07-01
- **最近更新**：2026-07-01
- **最近核实**：2026-07-01
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-01｜支持｜[[2026-07-01-SkillOpt]]
  - 实验论文｜2026-07-01｜支持｜[SkillOpt: A Systematic Controllable Text-Space Optimizer for Agent Skills](https://arxiv.org/html/2605.23904v2)｜论文原文；阅读笔记见来源
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：SkillOpt 筛子 梯度

> 常见误解是"SkillOpt 用 ground truth、RL 用 reward"——但 verifier↔judge 是评分手段的正交选择，不构成框架级分野（agent-lightning 的 calc_x 恰用 ground-truth 可验证 reward，SkillOpt 也把 reward-free/preference-driven gate 列为未来工作）。**真正的区别在"分数拿去干什么"**：SkillOpt 把分数当**选择/门控信号**（bundle 级比较是否严格超过当前，ties rejected，accept/reject 一份候选 skill），类比 model selection / early stopping；RL 把 reward 当**梯度信号**（算 advantage → PPO/GRPO 更新权重），类比反向传播。前者离散 accept/reject 改文本，后者连续参数更新——这才是两条路。这条也把 SkillOpt 归入**拒绝采样谱系**：与 [[rejection-sampling-finetuning]]（RAFT）同源"打分筛选、只留改进"，区别只是 RAFT 筛**样本**、SkillOpt 筛**编辑**；而"打分做梯度"的 RL 是另一族。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2607f03c
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 skillopt `contrasts` rejection-sampling…→skillopt `contrasts` rejection-sampling…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 2039f5c5
