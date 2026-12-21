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
- **关于关系**：[[ephemeral-environment]] `contrasts` [[testcontainers]]；[[testcontainers]] `contrasts` [[ephemeral-environment]]
- **来源**：[[Vibe-Coding系列12：测试环境即代码]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 ephemeral environment/Testcontainers（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> docker-compose 是"你维护一个环境"，Testcontainers 是"测试自己创建环境"，Ephemeral Environment 是"每个 PR 拥有自己的世界"。三者不是替代关系，而是不同粒度的环境隔离。
