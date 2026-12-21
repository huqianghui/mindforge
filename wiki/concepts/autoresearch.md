---
title: "AutoResearch"
created: "2026-04-13"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - ai-research
  - automation
  - karpathy
aliases:
  - "AutoResearch"
  - "自动化研究"
related:
  - "[[agent-loop-architecture]]"
  - "[[bitter-lesson]]"
  - "[[loop-engineering]]"
---

# AutoResearch

## 摘要

AutoResearch（Karpathy 提出）不是"AI 做研究"，而是在受控搜索空间中的自动化爬坡——更接近 AutoML 和进化搜索。与 Ralph Loop 的核心区别在于选择机制：Ralph Loop 只有 done/not-done（可行解查找），AutoResearch 有分数比较、历史最优和回滚（优化搜索）。其五约束设计模式（单一可变面、固定评估、强制预算、diff 迭代、自动回滚）是最可复用的模式。

## Claims

### Claim: AutoResearch 是受控搜索空间中的自动化爬坡
- **ID**：autoresearch-c01
- **来源**：[[AutoResearch概念澄清]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 不是"AI 做研究"，而是自动化 hill-climbing，更接近 AutoML 和进化搜索。

### Claim: Ralph Loop 与 AutoResearch 的核心区别是选择机制
- **ID**：autoresearch-c02
- **来源**：[[AutoResearch概念澄清]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> Ralph Loop 只有 done/not-done（fixed-point iteration），AutoResearch 有 score comparison + history of best + rollback（evolutionary search）。

### Claim: AutoResearch vs AutoML 的区别在搜索空间动态性
- **ID**：autoresearch-c03
- **来源**：[[AutoResearch概念澄清]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> AutoML 搜索静态人定义参数空间，AutoResearch 允许 agent 通过修改训练代码创建全新搜索维度。

### Claim: 五约束设计模式是最可复用的模式
- **ID**：autoresearch-c04
- **来源**：[[AutoResearch概念澄清]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 单一可变面、固定评估、强制预算、diff 迭代、自动回滚——满足全部五条即可在任意领域进行安全的 autonomous agent 实验。

### Claim: AutoResearch 结构映射到 Agent Runtime
- **ID**：autoresearch-c05
- **来源**：[[AutoResearch概念澄清]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> program.md = Skill, train.py = Tool/MCP, prepare.py = Harness, metric = Eval/Feedback, git = Memory, loop = Agent Runtime Loop。

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5

## 关联概念

- [[agent-loop-architecture]] — `uses` AutoResearch 的循环结构本质上是特化的 Agent Loop
- [[bitter-lesson]] — `implements` AutoResearch 体现了 Bitter Lesson 的"计算胜过人工知识"原则
- [[loop-engineering]] — `contrasts` AutoResearch 是 Loop Engineering 外循环里可插拔的"单任务执行内核"之一，区别于 Ralph Loop 在于 selection 机制

## 来源日记

- [[AutoResearch概念澄清]] — 概念辨析与架构映射
