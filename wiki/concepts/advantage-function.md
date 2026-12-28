---
title: "优势函数（Advantage Function）"
created: "2026-07-07"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - reinforcement-learning
  - advantage
  - variance-reduction
  - policy-gradient
  - ai-theory
aliases:
  - "优势函数"
  - "Advantage Function"
  - "Advantage"
  - "优势"
related:
  - "[[reinforcement-learning]]"
  - "[[rejection-sampling-finetuning]]"
  - "[[skillopt]]"
  - "[[verl]]"
  - "[[online-learning]]"
  - "[[process-reward-model]]"
---

# 优势函数（Advantage Function）

## 摘要

优势函数 $A(s,a)=Q(s,a)-V(s)$ 是强化学习里区分「一个动作好不好」的核心构造——它把**绝对好坏**（reward/return）减掉一个**状态基线** $V(s)$，得到**相对好坏**：这个动作比当前状态下的平均动作强多少。这一步「减基线」不是可有可无的技巧，而是 RL 与 Harness 的分水岭：Harness（memory/RAG/reflection）只用绝对的 reward/结果信号（"这条轨迹成功了，记下来"），而 RL（PPO/GRPO/JitRL）用带基线的 advantage，只推高「比局部平均更好」的动作。基线对同一状态下所有动作是公共的，减掉它**不改变改进方向的期望（无偏）却大幅降低方差**——这在 RL 里的正式名字叫 variance reduction。同一个 advantage 语言可以有完全不同的实现空间：GRPO 用组内归一化把它算进梯度、PPO 用 GAE、JitRL 用非参数 kNN 平均把它加进 logits——advantage 是它们共享的语言，「进梯度还是进 logits」才是它们的分野。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[advantage-function-c01]] advantage = 减掉状态基线后的「相对好坏」，与 reward/return 的绝对性相区分（可用 · active）
- [[advantage-function-c02]] 减基线的意义是 variance reduction——抵消「状态本身有多容易」这个公共偏置（可用 · active）
- [[advantage-function-c03]] 用不用 advantage 是 Harness 与 RL 的分水岭——reward 用法光谱（可用 · active）
- [[advantage-function-c04]] 同一个 advantage 语言，多种实现空间——进梯度 vs 进 logits（可用 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-07-07：从 [[2026-07-06-CL-RL全景与JitRL]] 抽取，把散落在 RAFT（reward 当过滤阈值）、skillopt（分数当门控信号）、reinforcement-learning（GRPO 组内相对优势）里的 advantage 相关论据归口成独立原子概念页，补齐 RL cluster 缺失的基础构造页。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4

## 关联概念

- [[reinforcement-learning]] — `part-of` 优势函数是 RL 策略改进的核心构造，GRPO/PPO/RLVR 都以 advantage 为梯度信号
- [[process-reward-model]] — `contrasts` advantage 是从 outcome 反推每步相对贡献（免标注但高方差），PRM 是直接标注每步质量（高成本但低方差）——同一"步骤级信号"问题的两种解法（候选）

## 来源日记

- [[2026-07-06-CL-RL全景与JitRL]] — 第四节 reward/return/value/advantage 四量辨析、减基线的 variance reduction、reward 用法光谱
- [[2026-07-07-LifeSkill]] — advantage 的非参数（JitRL）vs 参数化（GRPO/PPO）实现对照

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 advantage-function `part-of` reinforcement-learning｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 47ffd191
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜去掉关系 advantage-function `contrasts` rejection-sampling-finetuning｜—｜退役关系 [[advantage-function]] `contrasts` [[rejection-sampling-finetuning]]：拒绝采样微调不用优势函数，对比对象不对（2026-12-25 用户确认）｜校验 0d9c4b8a
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜去掉关系 advantage-function `contrasts` skillopt｜—｜退役关系 [[advantage-function]] `contrasts` [[skillopt]]：SkillOpt 是文本空间优化器，不用优势函数（2026-12-25 用户确认）｜校验 f977c3be
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜去掉关系 advantage-function `uses` verl｜—｜退役关系 [[advantage-function]] `uses` [[verl]]：方向反了：VERL 实现优势函数（2026-12-25 用户确认）｜校验 ad18a2bd
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜改回候选 advantage-function `contrasts` process-reward-model｜—｜改为候选 [[advantage-function]] `contrasts` [[process-reward-model]]：对比成立但无 Claim（2026-12-25 用户确认）｜校验 3f2b111f
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜改回候选 advantage-function `grounds` online-learning｜—｜改为候选 [[advantage-function]] `grounds` [[online-learning]]：关系弱（2026-12-25 用户确认）｜校验 e3fe6b87
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 advantage-function `grounds` online-learning｜—｜退役 [[advantage-function]] `grounds` [[online-learning]]：说明讲优势函数与 harness / RL 的分界，与在线学习无关（2026-12-28 /evolve-wiki 逐条确认）｜校验 239c9e1c
