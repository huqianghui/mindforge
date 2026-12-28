---
title: "缩放定律（Scaling Laws）"
created: "2026-04-17"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - ai-theory
  - scaling
  - computation
  - deep-learning
aliases:
  - "缩放定律"
  - "Scaling Laws"
  - "Scaling Law"
related:
  - "[[bitter-lesson]]"
  - "[[continual-self-improving-ai]]"
  - "[[reinforcement-learning]]"
---

# 缩放定律（Scaling Laws）

## 摘要

Scaling Laws（缩放定律）是描述模型性能与计算资源（参数量、数据量、训练计算量）之间幂律关系的经验公式。它是 Bitter Lesson 的"数学证明"——量化回答了"投入更多计算到底能换来多少性能"这个问题。

Scaling Laws 与 Bitter Lesson 的关系：后者是定性方法论（"计算终将胜出"），前者是定量经验公式（"性能与计算的具体关系"）。两者互补但层次不同。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[scaling-laws-c01]] Scaling Laws 是 Bitter Lesson 的定量化证明（可用 · active）
- [[scaling-laws-c02]] 训练数据需求呈幂律增长（可用 · active）
- [[scaling-laws-c03]] 数据规模-多样性 scaling 在具身域三种数据形态上成立——人类视频预训练、跨平台机器人数据、天然带 action 的驾驶数据（待验证 · active）

**说明本页关联的 Claim**

- 本页 `implements` [[bitter-lesson]]：[[scaling-laws-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-03-21：从 Bitter Lesson 角度首次系统对比 Scaling Laws。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2

## 关联概念

- [[bitter-lesson]] — `implements` Scaling Laws 是 Bitter Lesson 的定量化实现
- [[continual-self-improving-ai]] — `constrains` 数据幂律增长约束驱动了自我改进方法

## 来源日记

- [[2026-03-21-The-Bitter-Lesson]] — Section 五 Scaling Laws 与 Bitter Lesson 的精确对比
- [[2026-03-22-Continually-Self-Improving-AI]] — 训练数据幂律增长约束

## 修改记录

- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[scaling-laws]] `constrains` [[continual-self-improving-ai]]｜—｜批准关系 [[scaling-laws]] `constrains` [[continual-self-improving-ai]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 5c2fad87
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 scaling-laws `grounds` reinforcement-learning｜—｜改为候选 [[scaling-laws]] `grounds` [[reinforcement-learning]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ecef351f
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 scaling-laws `grounds` reinforcement-learning｜—｜退役 [[scaling-laws]] `grounds` [[reinforcement-learning]]：RL 上的缩放规律仍在验证，grounds 说重了；算力加通用方法这层已由 bitter-lesson grounds reinforcement-learning 表达（2026-12-28 /evolve-wiki 逐条确认）｜校验 da07baa2
