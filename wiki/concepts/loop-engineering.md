---
title: "Loop Engineering"
created: "2026-06-16"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - loop-engineering
  - harness-engineering
  - agentic-engineering
  - automation
aliases:
  - "Loop Engineering"
  - "循环工程"
related:
  - "[[agent-paradigms]]"
  - "[[autoresearch]]"
  - "[[cybernetics-agent-design]]"
  - "[[feedback-loop]]"
  - "[[generation-evaluation-separation]]"
  - "[[harness-engineering]]"
  - "[[personal-knowledge-compiler]]"
  - "[[agent-harness]]"
---

# Loop Engineering

## 摘要

Loop Engineering（循环工程，2026 年出现的新词）是 Agentic Engineering 的**时间维度切片**——关心反馈如何跨轮组织、人何时退出循环。它最大的概念陷阱是同一个词指着**两个不同高度的对象**：内循环（单任务的 Intent→Action→Observation→Adjustment 反馈环，⊂ Harness 的 Eval 层）和外循环（替代人类 prompter、自动发现并编排多个内循环的自治系统，⊃ Harness）。它的真正增量不在"治理/控制/验证"的复述，而在两个被低估的洞察：① **verifier 谱系**——循环形状由验证信号来源决定（Compiler>Test>Runtime>Product>Review），验证应主动"左移"；② **operator→designer 的角色跃迁**——从"按回车的人"变成"设计那个替你按回车的系统的人"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[loop-engineering-c01]] Loop Engineering 一词指着内循环与外循环两个不同高度的对象（待验证 · active）
- [[loop-engineering-c02]] 外循环的最小内核是"自动发现 + workflow + 重复 + 跨轮记忆"，自动发现是分水岭（待验证 · active）
- [[loop-engineering-c03]] 循环的形状由它的验证信号来源决定，且验证应主动"左移"（待验证 · active）
- [[loop-engineering-c04]] Loop Engineering 横切了 Harness 的边界——一半是旧（内循环），一半是新（外循环）（待验证 · active）
- [[loop-engineering-c05]] Ralph Loop 是外循环里"单任务执行"那一格的一种可插拔实现（待验证 · active）
- [[loop-engineering-c06]] cron job 与 dynamic workflow 是两根正交的轴——WHEN vs HOW（待验证 · active）
- [[loop-engineering-c07]] Loop Engineering 的核心是 operator→designer 的角色跃迁（待验证 · active）
- [[loop-engineering-c08]] 外循环已收敛成成熟落地栈，五团队独立得出"瓶颈是基础设施，不是智能"（待验证 · active）
- [[loop-engineering-c09]] 外循环的安全总纲是"管道自动化，判断留给人"——按 verifier 强弱分级自治（待验证 · active）
- [[loop-engineering-c10]] 无人值守的外循环要三个互相独立的部件——触发器 ≠ 记忆 ≠ trace（待验证 · active）
- [[loop-engineering-c11]] 瓶颈是基础设施不是智能——外循环补的是无状态控制器的"身体"（待验证 · active）
- [[loop-engineering-c12]] 单循环有四个结构性死法，解法全部是拓扑性的——设计单位从单循环升级为循环的网络（待验证 · active）
- [[loop-engineering-c13]] 拓扑买来复杂度但买不来与现实的接触——循环之图必须有图外的锚点，持久的轴是 ungrounded vs grounded（待验证 · active）
- [[loop-engineering-c14]] 图不总是更省——单轮通过率低于约 50% 时并行图比顺序循环更贵，该盯的指标是 cost per successful completion（待验证 · active）
- [[loop-engineering-c15]] 适合做成外循环的工作流有三个特征（待验证 · active）

**说明本页关联的 Claim**

- 本页 `extends` [[agent-harness]]：[[loop-engineering-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-06-15：概念澄清篇确立内/外循环双高度框架，定位 Loop Engineering 在 Prompt⊂Context⊂Harness 概念栈中是"时间维度切片"，并提出 verifier 谱系这一核心增量。
- 2026-06-16：实践篇把外循环最小内核落到个人知识库（PKC），验证"管道自动化、判断留给人"的分级自治可行，并提炼出"瓶颈是基础设施不是智能"的具身控制论洞察。
- 2026-08-07/08-16：Graph Engineering 讨论（Perez "From Loop Engineering to Graph Engineering"）把设计单位从单循环升级到循环的网络——四死法/拓扑解法/锚点论作为本页的自然延伸注入；成本红线（通过率 <50% 图更贵）补上并行化的成本判据。graph engineering（含义②循环网络）暂不独立建页，归口本页。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 4、长效 11

## 关联概念

- [[harness-engineering]] — `extends` Loop Engineering 是 Harness Engineering 的时间维度切片：内循环 ⊂ Harness 的 L6 Eval 层，外循环 ⊃ Harness（补上人退出后系统怎么自转）
- [[autoresearch]] — `contrasts` AutoResearch 与 Ralph Loop 同为外循环可插拔的"单任务执行内核"，区别在 selection 机制；AutoResearch 五约束正是外循环的保障性护栏
- [[generation-evaluation-separation]] — `uses` 外循环用 maker/checker 分离做独立验证（独立模型打分而非自评）
- [[personal-knowledge-compiler]] — `produces` 把 PKC 改造成外循环系统是 Loop Engineering 的一次落地实践
- [[feedback-loop]] — `implements` Loop Engineering 的内循环本质就是经典反馈闭环落在 Coding Agent 语境里
- [[cybernetics-agent-design]] — `implements` "模型是无状态控制器、外循环补其身体"是控制论的直接应用
- [[agent-harness]] — `extends` 横切 harness 的边界：内循环是旧的，外循环是新的

## 来源日记

- [[Loop-Engineering系列01：概念澄清]] — 内/外循环双高度、最小内核方程、verifier 谱系、与 Harness/Ralph 的边界、cron vs dynamic workflow
- [[Loop-Engineering系列02：知识库外循环实践]] — 把外循环装到 PKC 上：管道自动化判断留人、三件套、5loop×3phase、瓶颈是基础设施
- [[Graph-Engineering的三重含义]] — 单循环四死法与拓扑解法、锚点论（ungrounded vs grounded）、决策矩阵与成本红线
- [[2026-06-15-周一]] — 了解和学习 Loop Engineering（概念澄清）
- [[2026-06-16-周二]] — Loop Engineering 实践：把知识库改造成外循环系统

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 loop-engineering `extends` agent-harness；批准关系 loop-engineering `extends` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 876d5eb4
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[loop-engineering]] `contrasts` [[autoresearch]]｜—｜批准关系 [[loop-engineering]] `contrasts` [[autoresearch]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 876d5eb4
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[loop-engineering]] `implements` [[cybernetics-agent-design]]｜—｜批准关系 [[loop-engineering]] `implements` [[cybernetics-agent-design]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 876d5eb4
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[loop-engineering]] `implements` [[feedback-loop]]｜—｜批准关系 [[loop-engineering]] `implements` [[feedback-loop]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 876d5eb4
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[loop-engineering]] `produces` [[personal-knowledge-compiler]]｜—｜批准关系 [[loop-engineering]] `produces` [[personal-knowledge-compiler]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 876d5eb4
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 loop-engineering `uses` agent-paradigms｜—｜改为候选 [[loop-engineering]] `uses` [[agent-paradigms]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6a6ba3bc
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[loop-engineering]] `uses` [[generation-evaluation-separation]]｜—｜批准关系 [[loop-engineering]] `uses` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6a6ba3bc
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 loop-engineering `uses` agent-paradigms｜—｜退役 [[loop-engineering]] `uses` [[agent-paradigms]]：用户判断层面不同：只是类比，一个讲单个 agent 怎么思考，一个讲多轮反馈怎么组织（2026-12-28 /evolve-wiki 逐条确认）｜校验 ac9293ad
