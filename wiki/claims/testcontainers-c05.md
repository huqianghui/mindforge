---
title: "Testcontainers 已被 Docker 收购（AtomicJar），支持约 10 种语言，成为容器化集成测试事实标准"
id: testcontainers-c05
tags:
  - wiki
  - claim
---

### Claim: Testcontainers 已被 Docker 收购（AtomicJar），支持约 10 种语言，成为容器化集成测试事实标准
- **ID**：testcontainers-c05
- **关于**：[[testcontainers]]
- **来源**：[[Vibe-Coding系列12：测试环境即代码]]
- **首次出现**：2026-04-23
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[docker.com/blog/docker-whale-comes-atomicjar-maker](https://www.docker.com/blog/docker-whale-comes-atomicjar-maker-of-testcontainers)｜厂商官方
  - 官方文档｜2026-11-07｜支持｜[docker.com/press-release/testing-shifts-left-with-](https://www.docker.com/press-release/testing-shifts-left-with-docker-acquisition-of-atomicjar)｜厂商官方
  - 官方文档｜2026-11-07｜支持｜[testcontainers.com/getting-started](https://testcontainers.com/getting-started)｜厂商官方
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列12：测试环境即代码]]
- **复核**：2026-11-07 修订——依据：依据：Docker 官方博客 https://www.docker.com/blog/docker-whale-comes-atomicjar-maker-of-testcontainers ；新闻稿 https://www.docker.com/press-release/testing-shifts-left-with-docker-acquisition-of-atomicjar ；https://testcontainers.com/getting-started

> **修订说明（2026-11-07 修订）**：收购事实成立（Docker 于 2023-12-11 宣布收购 AtomicJar），“事实标准”也有 Docker 官方措辞支持。但“12 种语言”不准：Docker 博客写的是 Java、.NET、Go、Node.js 加另外 6 种（共约 10 种），testcontainers.com 现列出 13 项（含 Native）。
>
> 以下为原记录：
> 2023 年被 Docker 公司收购（AtomicJar）。Tier 1 语言支持：Java、Go、.NET、Node.js、Python。预置模块覆盖数据库（PostgreSQL/MySQL/MongoDB）、消息队列（Kafka/RabbitMQ）、缓存（Redis）、搜索/向量（Elasticsearch/Qdrant/Weaviate/Chroma）、云模拟（LocalStack/Azurite）。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 92a7923a
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 ce30bb95
