---
title: "ArchUnit 不是测试框架，而是借用 JUnit 运行环境的静态分析规则引擎"
id: architecture-testing-c01
tags:
  - wiki
  - claim
---

### Claim: ArchUnit 不是测试框架，而是借用 JUnit 运行环境的静态分析规则引擎
- **ID**：architecture-testing-c01
- **关于**：[[architecture-testing]]
- **来源**：[[Vibe-Coding系列11：架构测试全景]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列11：架构测试全景]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 ArchUnit（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> ArchUnit 读取编译后的 bytecode，构建依赖图，应用规则，返回违规结果。JUnit 只是它的"运行壳"——伪装成测试是为了零成本接入现有 CI 体系。其本质更接近 ESLint 之于 JavaScript。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5c148ba8
