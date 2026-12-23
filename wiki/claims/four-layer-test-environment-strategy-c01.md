---
title: "Testcontainers 的核心价值不是\"更方便启动 Docker\"，而是让每个测试拥有自己的 infrastructure"
id: four-layer-test-environment-strategy-c01
tags:
  - wiki
  - claim
---

### Claim: Testcontainers 的核心价值不是"更方便启动 Docker"，而是让每个测试拥有自己的 infrastructure
- **ID**：four-layer-test-environment-strategy-c01
- **关于**：[[four-layer-test-environment-strategy]]、[[testcontainers]]
- **关于关系**：[[four-layer-test-environment-strategy]] `uses` [[testcontainers]]
- **来源**：[[Vibe-Coding系列12：测试环境即代码]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列12：测试环境即代码]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 ArchUnit/四层（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 三种混乱的测试环境模式（本地手工 / docker-compose 共享 / E2E 本地能跑 CI 不行）导致数据污染和 flaky test。Testcontainers 让每个测试拥有独立的 infrastructure，从根本上解决隔离问题。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ad86f1d2
