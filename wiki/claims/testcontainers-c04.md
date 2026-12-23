---
title: "docker-compose 是静态环境，Testcontainers 是动态环境——设计目标不同"
id: testcontainers-c04
tags:
  - wiki
  - claim
---

### Claim: docker-compose 是静态环境，Testcontainers 是动态环境——设计目标不同
- **ID**：testcontainers-c04
- **关于**：[[testcontainers]]
- **来源**：[[Vibe-Coding系列12：测试环境即代码]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列12：测试环境即代码]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 Testcontainers（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> docker-compose = 静态环境（你维护一个环境），Testcontainers = 动态环境（测试自己创建环境）。关键差异：并发测试（TC 天然支持随机端口隔离）、数据污染（TC 每个 test 全新数据库）、CI 隔离（TC 自动创建/销毁）。docker-compose 适合小项目单 DB，Testcontainers 适合 CI 并发、微服务、flaky test 场景。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 97264e6a
