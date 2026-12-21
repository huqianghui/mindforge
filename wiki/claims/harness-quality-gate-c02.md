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
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 ArchUnit/质量门禁（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> Java 用 ArchUnit（包依赖规则、分层架构约束、命名规范、循环依赖检测），Python 用 import-linter / pytestarch，JavaScript/TypeScript 用 dependency-cruiser / eslint-plugin-boundaries。在 Harness CI 中作为测试 step 执行，失败即阻断 pipeline。
