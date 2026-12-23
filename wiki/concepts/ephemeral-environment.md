---
title: "Ephemeral Environment"
created: "2026-04-23"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - testing
  - devops
  - ci-cd
aliases:
  - "临时环境"
  - "短暂环境"
  - "Environment as a Service"
  - "EaaS"
related:
  - "[[testcontainers]]"
  - "[[harness-quality-gate]]"
---

# Ephemeral Environment

## 摘要

Ephemeral Environment（临时环境）是一种按需创建、用完销毁的全栈隔离环境方案，主要用于 PR 级别的全链路测试验证。它是测试环境隔离的最高层级——Testcontainers 解决测试函数级隔离，docker-compose 解决测试套件级隔离，而 Ephemeral Environment 解决 PR 级隔离。

核心方案分两类：Kubernetes 原生（vCluster、Tilt、Skaffold、Garden）和 EaaS 平台（Signadot、Bunnyshell、Speedscale）。其中 Signadot 的 MCP Server 支持是值得关注的前沿方向——允许 AI Coding Agent 自动创建沙箱环境进行验证。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ephemeral-environment-c01]] 测试环境隔离有三个粒度层级——Testcontainers < docker-compose < Ephemeral Environment（待验证 · active）
- [[ephemeral-environment-c02]] Signadot MCP Server 允许 AI Agent 自动创建沙箱环境（可用 · active）
- [[ephemeral-environment-c03]] 测试环境即代码（Test Environment as Code）有五个核心原则（待验证 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[testcontainers]]：[[ephemeral-environment-c01]]
- [[testcontainers]] `contrasts` 本页：[[ephemeral-environment-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2、确认 1

## 关联概念

- [[harness-quality-gate]] — `part-of` 质量门禁的环境基础设施层：给 CI 集成测试提供 PR 级隔离环境
- [[testcontainers]] — `contrasts` Testcontainers 解决测试级隔离，Ephemeral Environment 解决 PR 级隔离

## 来源日记

- [[2026-04-23-周四]] — Vibe Coding 系列12：测试环境即代码文章撰写

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 ephemeral-environment `part-of` harness-quality-gate；去掉关系 ephemeral-environment `extends` harness-quality-gate｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 9f50c10b
