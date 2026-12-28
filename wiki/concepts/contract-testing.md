---
title: "Contract Testing"
created: "2026-04-23"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - testing
  - microservices
aliases:
  - "契约测试"
  - "Consumer-Driven Contract Testing"
related:
  - "[[testcontainers]]"
  - "[[harness-quality-gate]]"
---

# Contract Testing

## 摘要

Contract Testing（契约测试）是验证微服务间 API 接口是否一致的测试方法，与集成测试（Testcontainers）互补而非竞争。契约测试验证"接口契约是否一致"（快速、无真实依赖），集成测试验证"代码与真实依赖是否正确协作"。

主流框架分为两种驱动模式：Consumer 驱动（Pact，多语言支持）和 Provider 驱动（Spring Cloud Contract，Spring Boot 深度集成）。PactFlow AI（2025）能从 OpenAPI spec 自动生成契约测试，代表 AI 辅助测试生成的前沿方向。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[contract-testing-c01]] 契约测试与集成测试互补——前者验证接口一致性，后者验证真实协作（待验证 · active）
- [[contract-testing-c02]] PactFlow AI 能从 OpenAPI spec 自动生成契约测试（可用 · active）
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 1

## 关联概念

- [[harness-quality-gate]] — `part-of` 契约测试是质量门禁测试层的一部分

## 来源日记

- [[2026-04-23-周四]] — Vibe Coding 系列12：测试环境即代码文章撰写

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 contract-testing `part-of` harness-quality-gate｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 8f1237b3
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[contract-testing]] `contrasts` [[testcontainers]]｜—｜批准关系 [[contract-testing]] `contrasts` [[testcontainers]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8f1237b3
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 contract-testing `contrasts` testcontainers｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 83ad72e8
