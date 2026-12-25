---
title: "实际存在两层 Harness——Platform Harness 和 User Harness"
id: meta-harness-c02
tags:
  - wiki
  - claim
---

### Claim: 实际存在两层 Harness——Platform Harness 和 User Harness
- **ID**：meta-harness-c02
- **关于**：[[meta-harness]]、[[agent-harness]]
- **关于关系**：[[meta-harness]] `extends` [[agent-harness]]
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **最近核实**：2026-04-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-16｜支持｜[[2026-04-16-Meta-Harness]]
  - 实验论文｜2026-04-16｜支持｜[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)｜论文原文；论文阅读笔记见来源
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 内置 Harness（Platform Harness）是 Agent 平台方提供的核心能力（如 Claude Code 的 compaction、Git 集成、子 Agent 生成）；外层 Harness（User Harness）是用户定制层（CLAUDE.md、Skills、GSD/Superpowers 等）。Terminal Bench 2.0 数据证实：同一模型换一层 Harness，性能排名可跳跃 28 位。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d3d563fe
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→meta-harness `extends` agent-harness｜不变｜边 Claim 归位：论断说明 [[meta-harness]] `extends` [[agent-harness]]（2026-12-25 用户确认按预判写回）｜校验 39ad4923
