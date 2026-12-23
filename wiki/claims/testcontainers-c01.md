---
title: "Testcontainers 用真实容器替代 mock 是集成测试的更好方案"
id: testcontainers-c01
tags:
  - wiki
  - claim
---

### Claim: Testcontainers 用真实容器替代 mock 是集成测试的更好方案
- **ID**：testcontainers-c01
- **关于**：[[testcontainers]]
- **来源**：[[2026-04-11-周六]]、[[2026-04-12-周日]]
- **首次出现**：2026-04-11
- **最近更新**：2026-04-12
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-11｜支持｜[[2026-04-11-周六]]
  - 推断｜2026-04-11｜支持｜[[2026-04-12-周日]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 Testcontainers（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> Testcontainers 按需启动 Docker 容器（数据库、消息队列、云服务模拟等），测试完自动销毁。常用模块：PostgreSQL、MySQL、Redis、Kafka、LocalStack（AWS 模拟）、MongoDB 等。相比传统 mock/嵌入式数据库方案，提供更接近生产环境的测试保真度。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ab4a9b0b
