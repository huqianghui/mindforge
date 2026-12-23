---
title: "四层防线是代码复用的真正解法"
id: code-reuse-four-layer-defense-c01
tags:
  - wiki
  - claim
---

### Claim: 四层防线是代码复用的真正解法
- **ID**：code-reuse-four-layer-defense-c01
- **关于**：[[code-reuse-four-layer-defense]]、[[architecture-constraint-over-agent-learning]]、[[code-reuse-in-agent-era]]
- **关于关系**：[[code-reuse-four-layer-defense]] `implements` [[code-reuse-in-agent-era]]；[[architecture-constraint-over-agent-learning]] `produces` [[code-reuse-four-layer-defense]]
- **来源**：[[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]]
  - 官方文档｜2026-11-24｜支持｜[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)｜官方仓库
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 代码复用（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 不让 agent 自己学会复用，而是用架构约束让它不得不复用。四层：CLAUDE.md 架构约束（最关键）> FEATURE.md 依赖边界 > Superpowers 流程嵌入复用检查 > Plugin 协作。

> 2026-12-23 合并重复 Claim：architecture-constraint-over-agent-learning-c01、code-reuse-in-agent-era-c03 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 bc64090a
- 2026-12-23 13:01｜Claude Code（合并重复）｜关于 code-reuse-four-layer-defense→code-reuse-four-layer-defense、arc…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 3aac1188
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→code-reuse-four-layer-defense `implemen…｜不变｜补「关于关系」：这条 Claim 说明了 code-reuse-four-layer-defense implements code-reuse-in-agent-era、architecture-constraint-over-agent-learning produces code-reuse-four-layer-defense｜校验 ae95bbd0
