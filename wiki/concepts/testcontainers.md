---
title: "Testcontainers"
created: "2026-04-11"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - testing
  - docker
  - ci-cd
aliases:
  - "Testcontainers"
related:
  - "[[contract-testing]]"
  - "[[ephemeral-environment]]"
  - "[[harness-quality-gate]]"
---

# Testcontainers

## 摘要

Testcontainers 是一个用真实 Docker 容器替代 mock 进行集成测试的框架。核心能力：按需启动容器（数据库、消息队列、云服务模拟等），测试完自动销毁。多语言支持（Java 最成熟、Python、JavaScript/TypeScript、Go、Rust、.NET），且有 Testcontainers Cloud 提供云端运行能力。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[testcontainers-c01]] Testcontainers 用真实容器替代 mock 是集成测试的更好方案（0.5 · active）
- [[testcontainers-c02]] Java 版 Testcontainers 最成熟，JUnit 4/5 原生集成（0.9 · active）
- [[testcontainers-c03]] 在 Harness CI 中可通过 Docker-in-Docker 或 Testcontainers Cloud 运行（0.4 · active）
- [[testcontainers-c04]] docker-compose 是静态环境，Testcontainers 是动态环境——设计目标不同（0.8 · active）
- [[testcontainers-c05]] Testcontainers 已被 Docker 收购（AtomicJar），支持约 10 种语言，成为容器化集成测试事实标准（0.8 · active）
- [[testcontainers-c06]] 推荐测试分层：Unit(mock) → Integration(Testcontainers) → E2E(Playwright+TC)（0.7 · active）

**也关于本页的 Claim**（主页面在别处）

- [[ephemeral-environment-c01]] 测试环境隔离有三个粒度层级——Testcontainers < docker-compose < Ephemeral Environment（0.7 · active）
- [[four-layer-test-environment-strategy-c01]] Testcontainers 的核心价值不是"更方便启动 Docker"，而是让每个测试拥有自己的 infrastructure（0.8 · active）

**说明本页关联的 Claim**

- [[ephemeral-environment]] `contrasts` 本页：[[ephemeral-environment-c01]]
- [[four-layer-test-environment-strategy]] `uses` 本页：[[four-layer-test-environment-strategy-c01]]
- 本页 `contrasts` [[ephemeral-environment]]：[[ephemeral-environment-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-23：从初始调研升级为深度实践认知。明确了 docker-compose vs Testcontainers 的本质差异（静态 vs 动态环境），以及 Testcontainers 在测试金字塔中的定位。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、确认 1

## 关联概念

- [[harness-quality-gate]] — `part-of` Testcontainers 是 Harness 质量门禁第 4 层（CI 编译与集成测试）的核心工具
- [[ephemeral-environment]] — `contrasts` Testcontainers 解决测试级隔离，Ephemeral Environment 解决 PR 级隔离
- [[contract-testing]] — `contrasts` Testcontainers 验证真实依赖协作，契约测试验证接口一致性，两者互补

## 来源日记

- [[2026-04-11-周六]] — Testcontainers 技术栈调查与研究；Harness 质量门禁中的 CI 集成测试
- [[2026-04-12-周日]] — 追踪任务延续
- [[2026-04-23-周四]] — Vibe Coding 系列12 深度分析：docker-compose vs Testcontainers 本质区别、12 语言生态、测试分层策略
