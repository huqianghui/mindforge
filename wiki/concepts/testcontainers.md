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
- [[testcontainers-c01]] Testcontainers 用真实容器替代 mock 是集成测试的更好方案（可用 · active）
- [[testcontainers-c02]] Java 版 Testcontainers 最成熟，JUnit 4/5 原生集成（可用 · active）
- [[testcontainers-c03]] Testcontainers Cloud 可作为替代运行时，Harness CI 的 DinD 配置尚缺一手证据（可用 · active）
- [[testcontainers-c04]] docker-compose 是静态环境，Testcontainers 是动态环境——设计目标不同（可用 · active）
- [[testcontainers-c05]] Testcontainers 已被 Docker 收购（AtomicJar），支持约 10 种语言，成为容器化集成测试事实标准（可用 · active）
- [[testcontainers-c06]] 推荐测试分层：Unit(mock) → Integration(Testcontainers) → E2E(Playwright+TC)（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[ephemeral-environment-c01]] 测试环境隔离有三个粒度层级——Testcontainers < docker-compose < Ephemeral Environment（待验证 · active）
- [[four-layer-test-environment-strategy-c01]] Testcontainers 的核心价值不是"更方便启动 Docker"，而是让每个测试拥有自己的 infrastructure（待验证 · active）

**说明本页关联的 Claim**

- [[ephemeral-environment]] `contrasts` 本页：[[ephemeral-environment-c01]]
- [[four-layer-test-environment-strategy]] `uses` 本页：[[four-layer-test-environment-strategy-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——修订 1（compose 静态 vs TC 动态：补 Compose 模块限定，随机端口按官方文档确认）、确认 1（测试分层：Azurite / WireMock 官方模块与录制回放）；两条改为理论与方法类；上次均为 2026-11-07 长效
- 2026-12-28：/revalidate——确认 1（真实依赖替代 mock，官方 Getting Started；改为理论与方法类；上次 2026-11-07 长效，依据只是库内无矛盾）
- 2026-04-23：从初始调研升级为深度实践认知。明确了 docker-compose vs Testcontainers 的本质差异（静态 vs 动态环境），以及 Testcontainers 在测试金字塔中的定位。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、确认 1

## 关联概念

- [[harness-quality-gate]] — `part-of` Testcontainers 是 Harness 质量门禁第 4 层（CI 编译与集成测试）的核心工具
- [[contract-testing]] — `contrasts` Testcontainers 验证真实依赖协作，契约测试验证接口一致性，两者互补

## 来源日记

- [[2026-04-11-周六]] — Testcontainers 技术栈调查与研究；Harness 质量门禁中的 CI 集成测试
- [[2026-04-12-周日]] — 追踪任务延续
- [[2026-04-23-周四]] — Vibe Coding 系列12 深度分析：docker-compose vs Testcontainers 本质区别、12 语言生态、测试分层策略

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 testcontainers `part-of` harness-quality-gate｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 30ec9b2d
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[testcontainers]] `contrasts` [[contract-testing]]｜—｜批准关系 [[testcontainers]] `contrasts` [[contract-testing]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 30ec9b2d
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 testcontainers `contrasts` ephemeral-environment｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 9ae09632
