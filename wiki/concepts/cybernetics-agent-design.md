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
- [[cybernetics-agent-design-c01]] Agent 与控制系统是结构同构，不是类比（0.8 · active）
- [[cybernetics-agent-design-c02]] 共轭变换是 Agent 失败的首要原因——表示错误 > 推理错误（0.8 · active）
- [[cybernetics-agent-design-c03]] 控制能力公式——Agent 失败 ≠ 模型不行（0.8 · active）
- [[cybernetics-agent-design-c04]] 控制论五层是正交维度，不是串行层级（0.8 · active）
- [[cybernetics-agent-design-c05]] L5 Runtime 是控制论框架的映射缺位——状态观测器（0.7 · active）
- [[cybernetics-agent-design-c06]] 三套框架互补——搭系统用六层，调系统用三层，设计决策回控制论（0.8 · active）
- [[cybernetics-agent-design-c07]] bounded autonomy 与 ODD 安全退出是调节器框架的物理域实例；MPC receding horizon 是"规划一长段、执行一小段"的控制论正形（0.7 · active）
- [[cybernetics-agent-design-c08]] Cybernetics 与 Kubernetes 同出"舵手"，Harness 出自"马具"——前者讲调节一个可观测的系统，后者讲利用一股不完全可控的力量；所以 harness 是柔性控制，要多层防线叠加（0.7 · active）
- [[cybernetics-agent-design-c09]] 先分清 Regulation 与 Optimization——优化回答"怎样最好"，调节回答"偏了怎么办"；做 agent 先问 Governance（边界），再问 Regulation（维持什么），然后才是 Control 与 Orchestration（0.7 · active）
- [[cybernetics-agent-design-c10]] 判断一个机制属于控制还是学习看四条——改不改参数、时间尺度、有没有稳定性保证、目标是当前任务还是模型本身；落到工程上的优先级是 Harness-First，离线训练次之，在线学习和 RL 最后（0.7 · active）

**也关于本页的 Claim**（主页面在别处）

- [[harness-engineering-c10]] 控制论是 Harness Engineering 的理论根基——三层控制模型（0.85 · active）

**说明本页关联的 Claim**

- [[conjugate-transformation]] `part-of` 本页：[[cybernetics-agent-design-c02]]
- 本页 `grounds` [[agent-harness]]：[[cybernetics-agent-design-c08]]、[[cybernetics-agent-design-c10]]
- 本页 `grounds` [[harness-engineering]]：[[harness-engineering-c10]]
- 本页 `part-of` [[online-learning]]：[[cybernetics-agent-design-c10]]
- [[online-learning]] `part-of` 本页：[[cybernetics-agent-design-c10]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 补抽《控制论相关概念澄清》——此前只有在线学习两节进了 [[online-learning]]，本次补词源与 Control/Harness、Regulation 与四个治理词、控制与学习的判断规则和三层架构 3 条，负反馈与 reward 的区别归 [[negative-feedback]]。

- 2026-04-17：首次从控制论视角系统审视 Agent 设计，发现 L5 Runtime 映射缺位——控制论对"状态基础设施"缺乏显式建模。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 6

## 关联概念

- [[harness-engineering]] — `grounds` 控制论是 Harness Engineering 的理论根基
- [[skill-runtime]] — `contrasts` Skill Runtime 对应控制论中缺位的 L5 状态观测层
- [[negative-feedback]] — `part-of` 负反馈是控制论的核心机制之一
- [[reconciliation-loop]] — `implements` Kubernetes controller 的调和循环是控制论反馈闭环的工程形态
- [[online-learning]] — `part-of` 四概念辨析里的一档：控制层不改参数，在线学习把控制器写进模型内部（自适应控制）
- [[requisite-variety]] — `grounds` Regulation 立场与约束维度匹配不确定性的定律依据
- [[regulation-first-design]] — `part-of` 按调节回路顺序组织项目 harness 的操作方法
- [[agent-harness]] — `grounds` 调节可观测的系统与驾驭不完全可控的力量之分：harness 是柔性控制，要多层防线叠加

## 来源日记

- [[2026-04-17-周五]] — 阅读《控制论与科学方法论》，整理控制论与 Agent 设计的映射
- [[控制论相关概念澄清]] — 词源、Control 与 Harness、Regulation 与 Optimization、四个治理词、控制与学习的判断规则、三层架构
