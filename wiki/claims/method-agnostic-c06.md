---
title: "environment-agnostic 是 method-agnostic 的环境侧孪生"
id: method-agnostic-c06
tags:
  - wiki
  - claim
---

### Claim: environment-agnostic 是 method-agnostic 的环境侧孪生
- **ID**：method-agnostic-c06
- **关于**：[[method-agnostic]]、[[environment-agnostic]]
- **关于关系**：[[environment-agnostic]] `contrasts` [[method-agnostic]]
- **来源**：[[skillopt]]
- **首次出现**：2026-07-01
- **最近更新**：2026-07-02
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-01｜支持｜[[skillopt]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：environment-agnostic SkillOpt

> SkillOpt 的 `ReflACTTrainer.train()` 编排六阶段流水线，但不认识任何 benchmark——所有 rollout/数据加载通过 `EnvAdapter` 接口回调。接新任务不改 trainer，只写一个 adapter。这与 agent-lightning "换算法只换槽位"同构，区别是这里换的是 **environment** 不是 algorithm。两者共同揭示：把"什么会变"隔离进一个契约层，是让框架长期可扩展的通用手法。

## 修改记录

- 2026-12-23 13:00｜迁移（第 8 批）｜首次出现 2026-07→2026-07-01；证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 整理证据项；「首次出现」原只写到月份，按 git 中首次出现补为 2026-07-01｜校验 3a2e2f65
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 method-agnostic `contrasts` environment…→environment-agnostic `contrasts` method…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 9b68ff91
