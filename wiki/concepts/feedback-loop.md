---
title: "反馈闭环（Feedback Loop）"
created: "2026-04-17"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - systems-thinking
  - control-theory
  - harness-engineering
  - knowledge-management
aliases:
  - "反馈闭环"
  - "Feedback Loop"
  - "闭环控制"
related:
  - "[[generation-evaluation-separation]]"
  - "[[harness-engineering]]"
  - "[[personal-knowledge-compiler]]"
  - "[[negative-feedback]]"
---

# 反馈闭环（Feedback Loop）

## 摘要

反馈闭环是系统将输出结果回传为输入、驱动持续修正的结构性机制。区分"线性工具链"和"控制系统"的关键判据就是：是否有闭环。在 AI Agent 领域，反馈闭环横跨 Harness 工程（执行-评估-修正）、知识管理（实践-提取-验证-更新）和 Meta-Harness（Propose → Evaluate → Log → Repeat）三大领域。

收敛性公式：收敛性 = 约束强度 × 反馈频率 / 执行自由度。没有闭环的系统只能"跑"，不能"收敛"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[feedback-loop-c01]] 反馈闭环是区分线性工具链和控制系统的关键（待验证 · active）
- [[feedback-loop-c02]] Meta-Harness 的四步闭环是自动化 Harness 优化的核心（可用 · active）
- [[feedback-loop-c03]] 知识管理也需要反馈闭环——日记到 wiki 的循环（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[reconciliation-loop-c01]] 事件路径负责"及时"、定时扫描负责"全"——可靠性来自两路都读当前状态再比对修正；修复要幂等，调节器只自动修它能安全修的，其余交给人（可用 · active）
- [[six-layer-thinking-loop-c01]] 六层是为练习方便整合出来的，不是公认量表；L6 回到 L1 就是负反馈结构——判断和现实之间的偏差拿回来修正下一轮判断（待验证 · active）

**说明本页关联的 Claim**

- [[meta-harness]] `implements` 本页：[[feedback-loop-c02]]
- [[personal-knowledge-compiler]] `uses` 本页：[[feedback-loop-c03]]
- [[reconciliation-loop]] `is-a` 本页：[[reconciliation-loop-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-17：反馈闭环概念在三个领域（Agent 工程、知识管理、Meta-Harness）的统一视角首次建立。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2、待定 1
- 2026-11-14：运维域调和实例升格为 [[reconciliation-loop]] 独立页，本页保留原 Claim 并指向。
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 1（Meta-Harness 四步闭环与 50.0 / 34.6，arXiv 2603.28052 Table 3）
- 2026-12-21：重复 Claim feedback-loop-c04 并入 [[reconciliation-loop-c01]] 后删除

## 关联概念

- [[harness-engineering]] — `grounds` 反馈闭环是 Harness 认知系统（L6 Eval）的核心

## 来源日记

- [[Claude-Code系列07：Harness分层架构]] — 线性工具链 vs 控制系统的区分
- [[2026-04-16-Meta-Harness]] — Steering Loop 四步闭环
- [[PKC系列02：个人知识编译器进化]] — 知识管理反馈闭环
- [[2026-10-26-周一]] / [[Azure资源标签守护：事件订阅与定时扫描的自动修复]] — 事件 + 定时扫描双路调和、幂等修复、告警只交接自动化解决不了的问题（运维域实例）

## 修改记录

- 2026-12-25 14:23｜人工（/edge-claims 确认）｜去掉关系 feedback-loop `uses` personal-knowledge-compiler｜—｜退役关系 [[feedback-loop]] `uses` [[personal-knowledge-compiler]]：方向反了：是 PKC 用反馈闭环（2026-12-25 第三轮）｜校验 f988c844
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[feedback-loop]] `grounds` [[harness-engineering]]｜—｜批准关系 [[feedback-loop]] `grounds` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f988c844
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 feedback-loop `uses` generation-evaluation-separation｜—｜改为候选 [[feedback-loop]] `uses` [[generation-evaluation-separation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9f185aa0
- 2026-12-28 10:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 feedback-loop `uses` negative-feedback｜—｜冲突检测边层面问题裁决（2026-12-28）：用户确认 negative-feedback is-a feedback-loop，父类 uses 子类读不通，删去｜校验 314babe2
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜去掉候选 feedback-loop `uses` generation-evaluation-separation｜—｜退役 [[feedback-loop]] `uses` [[generation-evaluation-separation]]：方向反了，改为 generation-evaluation-separation uses feedback-loop（2026-12-28 /evolve-wiki 逐条确认）｜校验 c01ece0c
