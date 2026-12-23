---
title: "ArchUnit 是 Java 架构测试的标准工具，Python/JS 有对应替代"
id: harness-quality-gate-c02
tags:
  - wiki
  - claim
---

### Claim: ArchUnit 是 Java 架构测试的标准工具，Python/JS 有对应替代
- **ID**：harness-quality-gate-c02
- **关于**：[[harness-quality-gate]]、[[architecture-testing]]
- **来源**：[[2026-04-11-周六]]
- **首次出现**：2026-04-11
- **最近更新**：2026-04-11
- **最近核实**：2026-04-11
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-11｜支持｜[[2026-04-11-周六]]
  - 官方文档｜2026-04-11｜支持｜[ArchUnit](https://www.archunit.org/)
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 ArchUnit/质量门禁（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> Java 用 ArchUnit（包依赖规则、分层架构约束、命名规范、循环依赖检测），Python 用 import-linter / pytestarch，JavaScript/TypeScript 用 dependency-cruiser / eslint-plugin-boundaries。在 Harness CI 中作为测试 step 执行，失败即阻断 pipeline。

> 2026-12-23 合并重复 Claim：harness-five-dimension-quality-gate-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 71838c99
- 2026-12-23 11:45｜Claude Code（合并重复）｜关于 harness-quality-gate、architecture…→harness-quality-gate、architecture…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 596f1f84
- 2026-12-23 14:51｜人工（用户裁决，Claude Code 执行）｜关于 harness-quality-gate、architecture-testi…→harness-quality-gate、architecture-testi…｜不变｜同义词合并：harness-five-dimension-quality-gate 是 04-13 引入方法类时照着复制出的同一件事，并入 harness-quality-gate；它的 implements harness-engineering 是被名字带偏的错边，不迁入｜校验 3d322c35
