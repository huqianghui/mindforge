---
title: "Harness Quality Gate"
created: "2026-04-11"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - devops
  - ci-cd
  - harness
  - quality
aliases:
  - "Harness 质量门禁"
  - "Quality Gate"
related:
  - "[[harness-engineering]]"
  - "[[generation-evaluation-separation]]"
---

# Harness Quality Gate

## 摘要

Harness 工程质量门禁体系是通过 pre-commit hook + Harness CI pipeline 构建的全链路质量保障方案，涵盖 5 个维度：代码格式 → 架构验证 → 代码检查 → CI 编译/集成测试 → 性能测试。每个维度覆盖 Java、Python、JavaScript/TypeScript 三种主要语言的工具链。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[harness-quality-gate-c01]] 质量门禁应覆盖 5 个递进维度——代码格式、架构验证、代码检查、CI 编译、性能测试（0.5 · active）
- [[harness-quality-gate-c02]] ArchUnit 是 Java 架构测试的标准工具，Python/JS 有对应替代（0.75 · active）
- [[harness-quality-gate-c03]] 架构质量门禁应扩展为四层体系——从 Lint 到 AI Review（0.5 · active）
- [[harness-quality-gate-c04]] 质量门禁延伸到运行时决策门控——"该不该执行"从布尔开关变成带校准 confidence 的阈值策略，策略函数至少三个输入：校准后概率、错误成本、人工复核成本（0.5 · active）

**说明本页关联的 Claim**

- [[confidence-calibration]] `grounds` 本页：[[harness-quality-gate-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-23：从初始 5 维度线性模型（代码格式→架构验证→代码检查→CI 编译→性能测试）演进为四层嵌套模型（Lint → 架构约束 → 模块化分析 → AI Review），新模型更强调层级递进关系和 AI 辅助层的价值。
- 2026-09-28：从开发期静态门禁（04 月四层模型）延伸到运行时决策门控——注入 Jev 文 + Computer Use 系列八 Claim；页面自 04-23 起首次更新，三条 stale Claims 维持原状态（DevOps 维度无新证据），新增维度为 active。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[harness-engineering]] — `contrasts` 名称类似但不同概念：Harness Quality Gate 是 DevOps 质量门禁，Harness Engineering 是 AI Agent 系统工程范式
- [[generation-evaluation-separation]] — `extends` 门禁是分离原则在"放行与否"这一步的工程化：开发期由 Lint/架构测试/AI Review 判，运行时由带 confidence 阈值的决策层判

## 来源日记

- [[2026-04-11-周六]] — Harness 工程质量门禁体系的完整 5 维度设计
- [[2026-04-12-周日]] — 追踪任务延续
- [[2026-04-23-周四]] — Vibe Coding 系列11 深化：四层架构质量门禁、AI 辅助 Review 层
- [[TypeSafe-Jev：可校准的决策原语]] — 生成与门控分离、confidence 阈值作交接点、阈值带错误成本三输入（2026-09-27）
- [[Computer-Use与Browser-Use系列08：Jev与Codex实践]] — 执行器入口的步数/时长/低置信度交回与独立验收器、有 stakes 动作人工确认（2026-09-27）
