---
title: "Brevity Constraints（简洁约束）"
created: "2026-04-30"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - prompt-engineering
  - LLM
  - evaluation
  - inverse-scaling
  - scale-aware
aliases:
  - "简洁约束"
  - "Inverse Scaling Reversal"
  - "Scale-Aware Prompt Engineering"
related:
  - "[[caveman-token-compression]]"
  - "[[scaling-laws]]"
  - "[[context-engineering]]"
---

# Brevity Constraints（简洁约束）

## 摘要

Brevity Constraints 指对 LLM 施加的输出长度约束（如"回答不超过 50 词"或"仅给出最终答案"）。论文 arXiv:2604.00025 揭示了一个反直觉的现象：在 inverse scaling 任务上，大模型在标准 prompt 下反而落后小模型 44.2pp，但施加简洁约束后大模型提升 +26.3pp，逆转了原有的性能层级。

这一发现的核心启示是 **Scale-Aware Prompt Engineering**——不同规模的模型需要不同的 prompt 策略，标准 benchmark 系统性低估了大模型在特定任务上的能力。但需审慎看待适用范围：简洁约束仅在 inverse scaling 问题（约占 7.7%）上有显著收益，对需要深度推理的任务（竞赛数学、复杂代码）可能严重损害性能，与 CoT/DeepSeek-R1/o1 所代表的"增加推理过程"范式存在根本矛盾。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[brevity-constraints-c01]] 简洁约束可逆转大小模型的性能排序（可用 · active）
- [[brevity-constraints-c02]] 简洁约束仅适用于 ~7.7% 的 inverse scaling 问题（可用 · active）
- [[brevity-constraints-c03]] 简洁约束与 Reasoning Model 范式存在根本矛盾（待验证 · active）
- [[brevity-constraints-c04]] RADAR（IRT-based Router）为 Problem-Aware Routing 提供可落地方案（可用 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-29：从论文中提取核心发现。与当前 Reasoning Model 主流趋势（CoT、extended thinking）存在范式矛盾——两者适用于不同问题类型。
- **2026-08-16**：全部 4 条 Claims 证据停在 2026-04-30（frontmatter `updated` 07-07 但未更新证据），维护标 stale，等新证据复核。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 2、长效 1、确认 1
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 1（三类问题占比，arXiv 2604.00025 全文核对）；另 1 条（大小模型排序逆转）查到 Direct 条件数字与论文不符，待审区积压未清、按规则未提议，仍为 stale

## 关联概念

- [[caveman-token-compression]] — `grounds` 为 Caveman 的"简洁约束提升准确率"提供学术支撑
- [[scaling-laws]] — `constrains` 简洁约束揭示 scaling laws 的非单调性——在特定任务上大模型反而表现差（候选）

## 来源日记

- [[2026-04-28-周二]] — 论文首次出现在 Caveman 研究中
- [[2026-04-29-周三]] — 精读论文，撰写详细笔记
- [[2026-04-29-简洁约束逆转模型性能层级]] — 完整论文笔记

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 brevity-constraints `extends` context-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 8ed3c24e
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 brevity-constraints `constrains` scaling-laws｜—｜改为候选 [[brevity-constraints]] `constrains` [[scaling-laws]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 74b9ad05
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[brevity-constraints]] `grounds` [[caveman-token-compression]]｜—｜批准关系 [[brevity-constraints]] `grounds` [[caveman-token-compression]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 74b9ad05
