---
title: "测试环境隔离有三个粒度层级——Testcontainers < docker-compose < Ephemeral Environment"
id: ephemeral-environment-c01
tags:
  - wiki
  - claim
---

### Claim: 测试环境隔离有三个粒度层级——Testcontainers < docker-compose < Ephemeral Environment
- **ID**：ephemeral-environment-c01
- **关于**：[[ephemeral-environment]]、[[testcontainers]]
- **关于关系**：[[ephemeral-environment]] `contrasts` [[testcontainers]]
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
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 ephemeral environment/Testcontainers（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> docker-compose 是"你维护一个环境"，Testcontainers 是"测试自己创建环境"，Ephemeral Environment 是"每个 PR 拥有自己的世界"。三者不是替代关系，而是不同粒度的环境隔离。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6a06d51a
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 ephemeral-environment `contrasts` testc…→ephemeral-environment `contrasts` testc…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 a30aaa0a
