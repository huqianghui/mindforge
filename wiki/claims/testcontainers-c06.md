---
title: "推荐测试分层：Unit(mock) → Integration(Testcontainers) → E2E(Playwright+TC)"
id: testcontainers-c06
tags:
  - wiki
  - claim
---

### Claim: 推荐测试分层：Unit(mock) → Integration(Testcontainers) → E2E(Playwright+TC)
- **ID**：testcontainers-c06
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

> Unit tests → mock（快速、无依赖）；Integration tests → Testcontainers（真实 DB/MQ/Cache）；E2E tests → Playwright + Testcontainers DB（全链路验证）。对于 Azure 云服务（AI Foundry、Speech），用 WireMock 录制/回放或 Azurite 模拟。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a854ba93
