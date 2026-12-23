---
title: "SDD 的角色分工是\"AI 起草，人类拍板，脚本验证，Git 记账\""
id: spec-driven-development-c05
tags:
  - wiki
  - claim
---

### Claim: SDD 的角色分工是"AI 起草，人类拍板，脚本验证，Git 记账"
- **ID**：spec-driven-development-c05
- **关于**：[[spec-driven-development]]
- **来源**：[[Spec-Kit系列00：SDD、TDD与V-Model融合]]
- **首次出现**：2026-07-20
- **最近更新**：2026-07-21
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-20｜支持｜[[Spec-Kit系列00：SDD、TDD与V-Model融合]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep wiki/Notes/paper 关键词，未见相反表述）；关键词 Power Inversion、V-Model、Test-First

> 四方分工：AI 负责起草规格与代码（生成），人类负责判断与批准（评估），确定性脚本负责验证追溯（凡可确定性计算的不交给 LLM），Git 负责审计追踪（每次拍板留痕）。这是 [[generation-evaluation-separation]] 在规格/合规域的实例，也符合 [[harness-engineering]] 的确定性外壳原则。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 70b8b4c6
