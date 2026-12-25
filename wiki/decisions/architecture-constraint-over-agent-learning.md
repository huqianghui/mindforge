---
title: "架构约束优于 Agent 自主学习：代码复用策略"
created: "2026-04-13"
updated: "2026-11-07"
tags:
  - wiki
  - decision
  - agent
  - code-reuse
decision_status: "active"
related_concepts:
  - "[[code-reuse-in-agent-era]]"
  - "[[harness-engineering]]"
related_methods:
  - "[[code-reuse-four-layer-defense]]"
---

# 架构约束优于 Agent 自主学习：代码复用策略

## 背景

Coding Agent 每次会话倾向从头实现功能而非复用已有代码，因为 agent 缺乏项目全局视角。需要决定解决策略：教 agent 学会复用，还是用架构约束强制复用？

## 选项分析

### 选项 A: 让 Agent 自己学会复用

- **优势**：不需要额外配置；理论上更灵活
- **劣势**：Agent 每次会话上下文有限，无法保证跨会话一致性；依赖模型能力提升
- **适用条件**：未来模型具备可靠的长期记忆和项目全局理解时

### 选项 B: 用架构约束强制复用

- **优势**：确定性高——规则一旦声明就生效；不依赖模型能力；CLAUDE.md 是现成机制
- **劣势**：需要人工维护架构规则；规则可能滞后于代码变化
- **适用条件**：当前模型能力下的务实方案

## 决策结论

- **选择**：架构约束强制复用（选项 B），通过四层防线实施
- **理由**：不让 agent 自己学会复用，而是用架构约束让它不得不复用。确定性优于概率性
- **放弃理由**：Agent 自主学习在当前模型能力下不可靠，跨会话上下文丢失严重
- **前提假设**：CLAUDE.md 等机制足够表达架构约束——如果约束表达力不足需寻找更强机制

## 影响范围

- **受影响的概念**：[[code-reuse-in-agent-era]]、[[harness-engineering]]
- **受影响的方法**：[[code-reuse-four-layer-defense]] 完全基于此决策

## 验证状态

- **验证方式**：在项目中配置 CLAUDE.md 架构约束，观察 Agent 是否遵守复用规则
- **当前状态**：未验证（分析充分，实践待开展）
- **验证证据**：待补充
- **复核提醒**：截至 2026-09-12 证据全部过线（stale，最近证据停 2026-04-13）、待用户复核；decision_status 是否调整由用户裁决，本次维护未变更。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[architecture-constraint-over-agent-learning-c02]] 语音轮次域实例——"不要主动追问"从提示词约束变为结构性不可能（by construction 而非 by instruction）（待验证 · active）
- [[architecture-constraint-over-agent-learning-c03]] 语音脚本朗读域实例——读题三代路径从 prompt 约束（隐式 assistant item / 显式 verbatim instructions）到机制约束（`pre_generated` 文本不进模型）；换模型后 prompt 约束漂移实证 by instruction 的脆弱；配套"能用机制绝不用 prompt"原则表与协议级开关（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[code-reuse-four-layer-defense-c01]] 四层防线是代码复用的真正解法（可用 · active）

**说明本页关联的 Claim**

- 本页 `produces` [[code-reuse-four-layer-defense]]：[[code-reuse-four-layer-defense-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-07：/revalidate 全库复核（证据分类）——长效 1

## 关联概念

- [[harness-engineering]] — `uses` CLAUDE.md 约束是 Harness 的核心

## 关联方法

- [[code-reuse-four-layer-defense]] — `produces` 此决策的实施方法

## 来源

- [[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]] — 代码复用问题深度分析
- [[Voice-Live系列09：脚本朗读的机制化]] — 读题三代路径（prompt 约束→机制约束）、代码与 prompt 分工原则表、决策清单五问

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 architecture-constraint-over-agent-learning `grounds` code-reuse-in-agent-era｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 39f7dbc0
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[architecture-constraint-over-agent-learning]] `uses` [[harness-engineering]]｜—｜批准关系 [[architecture-constraint-over-agent-learning]] `uses` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 39f7dbc0
