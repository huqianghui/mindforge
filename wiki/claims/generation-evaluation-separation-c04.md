---
title: "SDD 的\"AI 起草，人类拍板，脚本验证\"是分离原则在合规/规格验证域的实例"
id: generation-evaluation-separation-c04
tags:
  - wiki
  - claim
---

### Claim: SDD 的"AI 起草，人类拍板，脚本验证"是分离原则在合规/规格验证域的实例
- **ID**：generation-evaluation-separation-c04
- **关于**：[[generation-evaluation-separation]]、[[spec-driven-development]]
- **关于关系**：[[spec-driven-development]] `implements` [[generation-evaluation-separation]]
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
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> Spec-Driven Development 的角色分工"AI 起草，人类拍板，脚本验证，Git 记账"把生成（AI）与评估（人类批准 + 确定性脚本验证 Traceability）严格分开，且评估侧进一步分层：判断性评估归人类、可确定性计算的验证归脚本。这把分离原则从 Coding/文本生成域扩展到合规级规格验证域——V-Model 双轨中左轨规格（生成）与右轨测试规格（评估）的配对结构本身就是分离原则的方法论化。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 63b7a3ae
