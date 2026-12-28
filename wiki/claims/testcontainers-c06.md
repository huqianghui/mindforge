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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列12：测试环境即代码]]
  - 官方文档｜2026-12-28｜支持｜[Testcontainers Azurite Module](https://testcontainers.com/modules/azurite/)｜A lightweight server clone of Azure Storage，Java / Go / .NET / Python / Node / Rust 均有模块；另有 [Testcontainers WireMock Module](https://testcontainers.com/modules/wiremock/)（WireMock 官方维护）
  - 官方文档｜2026-12-28｜支持｜[WireMock Record and Playback](https://wiremock.org/docs/record-playback/)｜配合代理从真实 API 交互里 record stub mappings，支撑"云服务用录制 / 回放"；只证明每层工具可用，不证明这是最佳分层，Playwright 与 Testcontainers 合用本轮无官方示例
- **复核**：2026-12-28 确认——依据：[Testcontainers Azurite Module](https://testcontainers.com/modules/azurite/)、[WireMock Record and Playback](https://wiremock.org/docs/record-playback/)

> Unit tests → mock（快速、无依赖）；Integration tests → Testcontainers（真实 DB/MQ/Cache）；E2E tests → Playwright + Testcontainers DB（全链路验证）。对于 Azure 云服务（AI Foundry、Speech），用 WireMock 录制/回放或 Azurite 模拟。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a854ba93
- 2026-12-28 11:29｜/revalidate｜最近更新 2026-04-23→2026-12-28；时效类别 产品与服务→理论与方法；复核 2026-11-07 长效——依据：库内无矛盾：grep 过 Testcont…→2026-12-28 确认——依据：[Testcontainers Azuri…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：分层里用到的 Azurite、WireMock 都有 Testcontainers 官方模块，WireMock 官方文档支持从真实 API 录制 stub；改为理论与方法类｜校验 ecfea777
