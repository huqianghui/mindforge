---
title: "契约测试与集成测试互补——前者验证接口一致性，后者验证真实协作"
id: contract-testing-c01
tags:
  - wiki
  - claim
---

### Claim: 契约测试与集成测试互补——前者验证接口一致性，后者验证真实协作
- **ID**：contract-testing-c01
- **关于**：[[contract-testing]]
- **来源**：[[Vibe-Coding系列12：测试环境即代码]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 契约测试/Pact（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 测试金字塔从下到上：Unit（pytest/JUnit）→ Contract（Pact）→ Integration（Testcontainers）→ E2E（Playwright）。契约测试在不启动真实依赖的情况下验证服务间 API 接口，速度快、隔离好。
