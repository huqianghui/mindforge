---
title: "控制论 Agent 设计（Cybernetics-Agent Design）"
created: "2026-04-17"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - cybernetics
  - agent
  - control-theory
  - harness-engineering
  - methodology
aliases:
  - "Control Theory"
  - "控制论"
  - "控制论五层"
  - "Cybernetics Agent Design"
  - "控制论与 Agent 设计"
related:
  - "[[harness-engineering]]"
  - "[[skill-runtime]]"
  - "[[negative-feedback]]"
  - "[[reconciliation-loop]]"
  - "[[online-learning]]"
  - "[[requisite-variety]]"
  - "[[regulation-first-design]]"
  - "[[agent-harness]]"
---

# 控制论 Agent 设计（Cybernetics-Agent Design）

## 摘要

基于金观涛《控制论与科学方法论》的核心框架，提出 AI Agent 与控制系统的**结构同构**命题：Agent = 负反馈控制系统 + 共轭变换 + 随机探索。这不是类比，而是同构——控制论的三个基本机制恰好对应 Agent 设计的三个支柱。

由此推导出 Harness Engineering 的五层设计维度（控制论五层）和十条方法论硬规则，并与六层工程模型、三层控制模型形成互补的三套分析框架（WHY / WHAT / HOW）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[cybernetics-agent-design-c01]] Agent 与控制系统是结构同构，不是类比（待验证 · active）
- [[cybernetics-agent-design-c03]] 控制能力公式——Agent 失败 ≠ 模型不行（待验证 · active）
- [[cybernetics-agent-design-c04]] 控制论五层是正交维度，不是串行层级（待验证 · active）
- [[cybernetics-agent-design-c05]] L5 Runtime 是控制论框架的映射缺位——状态观测器（待验证 · active）
- [[cybernetics-agent-design-c06]] 三套框架互补——搭系统用六层，调系统用三层，设计决策回控制论（待验证 · active）
- [[cybernetics-agent-design-c07]] bounded autonomy 与 ODD 安全退出是调节器框架的物理域实例；MPC receding horizon 是"规划一长段、执行一小段"的控制论正形（待验证 · active）
- [[cybernetics-agent-design-c08]] Cybernetics 与 Kubernetes 同出"舵手"，Harness 出自"马具"——前者讲调节一个可观测的系统，后者讲利用一股不完全可控的力量；所以 harness 是柔性控制，要多层防线叠加（待验证 · active）
- [[cybernetics-agent-design-c09]] 先分清 Regulation 与 Optimization——优化回答"怎样最好"，调节回答"偏了怎么办"；做 agent 先问 Governance（边界），再问 Regulation（维持什么），然后才是 Control 与 Orchestration（待验证 · active）
- [[cybernetics-agent-design-c10]] 判断一个机制属于控制还是学习看四条——改不改参数、时间尺度、有没有稳定性保证、目标是当前任务还是模型本身；落到工程上的优先级是 Harness-First，离线训练次之，在线学习和 RL 最后（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[conjugate-transformation-c01]] Agent 失败的首要原因是表示错误而非推理错误（待验证 · active）
- [[harness-engineering-c10]] 控制论是 Harness Engineering 的理论根基——三层控制模型（待验证 · active）

**说明本页关联的 Claim**

- [[conjugate-transformation]] `part-of` 本页：[[conjugate-transformation-c01]]
- 本页 `grounds` [[agent-harness]]：[[cybernetics-agent-design-c08]]、[[cybernetics-agent-design-c10]]
- 本页 `grounds` [[harness-engineering]]：[[harness-engineering-c10]]
- [[online-learning]] `part-of` 本页：[[cybernetics-agent-design-c10]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 补抽《控制论相关概念澄清》——此前只有在线学习两节进了 [[online-learning]]，本次补词源与 Control/Harness、Regulation 与四个治理词、控制与学习的判断规则和三层架构 3 条，负反馈与 reward 的区别归 [[negative-feedback]]。

- 2026-04-17：首次从控制论视角系统审视 Agent 设计，发现 L5 Runtime 映射缺位——控制论对"状态基础设施"缺乏显式建模。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 6

## 关联概念

- [[harness-engineering]] — `grounds` 控制论是 Harness Engineering 的理论根基
- [[agent-harness]] — `grounds` 调节可观测的系统与驾驭不完全可控的力量之分：harness 是柔性控制，要多层防线叠加

## 来源日记

- [[2026-04-17-周五]] — 阅读《控制论与科学方法论》，整理控制论与 Agent 设计的映射
- [[控制论相关概念澄清]] — 词源、Control 与 Harness、Regulation 与 Optimization、四个治理词、控制与学习的判断规则、三层架构

## 修改记录

- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 cybernetics-agent-design `contrasts` skill-runtime｜—｜改为候选 [[cybernetics-agent-design]] `contrasts` [[skill-runtime]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6b225552
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉候选 cybernetics-agent-design `contrasts` skill-runtime｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 bb2a15f0
