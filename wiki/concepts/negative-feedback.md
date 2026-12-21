---
title: "负反馈（Negative Feedback）"
created: "2026-04-17"
updated: "2026-12-02"
tags:
  - wiki
  - concept
  - cybernetics
  - control-theory
  - agent
  - harness-engineering
aliases:
  - "负反馈"
  - "Negative Feedback"
  - "反馈控制"
related:
  - "[[agent-loop-architecture]]"
  - "[[cybernetics-agent-design]]"
  - "[[feedback-loop]]"
  - "[[harness-engineering]]"
  - "[[loop-engineering]]"
---

# 负反馈（Negative Feedback）

## 摘要

负反馈是控制论的核心机制，定义为系统通过比较当前状态与目标状态的偏差（error = goal - current_state）来驱动修正行为。在 AI Agent 设计中，负反馈是评估-修正循环的理论基础——没有可计算的 error function，就没有可收敛的系统。

负反馈不等于"失败后重试"，而是一个结构化的控制机制：定义误差、量化偏差、驱动修正、逐步收敛。反馈的强度和频率直接决定系统的收敛速度和稳定性。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[negative-feedback-c01]] 负反馈是 Agent 的"灵魂"——没有 error function 就没有系统（0.8 · active）
- [[negative-feedback-c02]] 反馈有三个等级——越结构化越稳定（0.8 · active）
- [[negative-feedback-c03]] Agent 设计中正面示范优于反面约束（0.7 · active）
- [[negative-feedback-c04]] 收敛性公式中反馈频率是关键因子（0.8 · active）
- [[negative-feedback-c05]] 负反馈和 reward 不是"两种反馈形式"——负反馈是纠偏信号、改的是输入、当步生效，reward 是训练信号、改的是参数、影响未来的行为分布（0.7 · active）
- [[negative-feedback-c06]] 个人思考也可以搭成负反馈闭环——六层循环的 L6 回到 L1，判断和现实之间的偏差拿回来修正下一轮判断；实践是下一轮觉察的起点，不是思考的终点（0.5 · active）

**也关于本页的 Claim**（主页面在别处）

- [[feedback-loop-c04]] 云资源治理域实例——事件路径负责"及时"、定时扫描负责"全"，可靠性来自两路都读当前状态再比对修正，而非任一路单独保证；调节器只自动修它能安全修的，其余交给人（0.75 · active）
- [[six-layer-thinking-loop-c01]] 六层是为练习方便整合出来的，不是公认量表；L6 回到 L1 就是负反馈结构——判断和现实之间的偏差拿回来修正下一轮判断（0.5 · active）

**说明本页关联的 Claim**

- [[feedback-loop]] `uses` 本页：[[feedback-loop-c04]]
- [[six-layer-thinking-loop]] `implements` 本页：[[negative-feedback-c06]]、[[six-layer-thinking-loop-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 补抽《控制论相关概念澄清》，新增"负反馈与 reward 的区别"一条。

- 2026-04-17：首次从控制论视角系统定义负反馈在 Agent 设计中的角色。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4

## 关联概念

- [[cybernetics-agent-design]] — `part-of` 负反馈是控制论三大机制之一
- [[harness-engineering]] — `grounds` 负反馈是 Harness 约束系统的理论基础
- [[feedback-loop]] — `part-of` 负反馈是反馈闭环的核心驱动机制
- [[agent-loop-architecture]] — `uses` Agent Loop 的每次迭代都是一次负反馈修正
- [[loop-engineering]] — `grounds` verifier 上限 = 控制器上限是负反馈控制论的直接推论

## 来源日记

- [[控制论与科学方法论]] — Section 3.3 负反馈的完整定义
- [[控制论相关概念澄清]] — 负反馈与 reward 的作用层级、快慢两层回路
- [[Claude-Code系列07：Harness分层架构]] — 三层控制模型中的负反馈角色
- [[如何训练自己的思考]] — 六层循环 L6 回到 L1、实践校验思维
