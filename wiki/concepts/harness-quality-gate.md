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
  - "Harness Five-Dimension Quality Gate"
  - "Harness 五维质量门禁"
related:
  - "[[harness-engineering]]"
  - "[[generation-evaluation-separation]]"
---

# Harness Quality Gate

## 摘要

Harness 工程质量门禁体系是通过 pre-commit hook + Harness CI pipeline 构建的全链路质量保障方案，涵盖 5 个维度：代码格式 → 架构验证 → 代码检查 → CI 编译/集成测试 → 性能测试。每个维度覆盖 Java、Python、JavaScript/TypeScript 三种主要语言的工具链。

## 适用条件

- **前置依赖**：Harness CI（或同类 CI/CD 平台）、pre-commit 框架、对应语言的工具链
- **适用场景**：团队协作的中大型项目，需要标准化质量保障
- **不适用场景**：个人实验性项目、一次性脚本

## 步骤

### Step 1: 代码格式检查（pre-commit hook）

- **输入**：git staged 文件
- **操作**：运行格式化工具自动修复代码风格
- **输出**：格式统一的代码
- **判断标准**：所有代码符合项目格式标准
- **工具链**：
  - Java: google-java-format / Spotless
  - Python: Black + isort
  - JS/TS: Prettier + ESLint --fix

### Step 2: 架构测试验证

- **输入**：项目代码
- **操作**：运行架构测试工具，验证包依赖规则、分层约束、命名规范
- **输出**：架构合规报告
- **判断标准**：无架构违规（包依赖方向正确、无循环依赖）
- **工具链**：
  - Java: ArchUnit
  - Python: import-linter / pytestarch
  - JS/TS: dependency-cruiser / eslint-plugin-boundaries

### Step 3: 代码检查器（Lint / Static Analysis）

- **输入**：项目代码
- **操作**：运行静态分析工具扫描代码缺陷、安全漏洞
- **输出**：Lint 报告 + 安全扫描结果
- **判断标准**：无 P0/P1 级 lint 错误，无已知安全漏洞
- **工具链**：
  - Java: SpotBugs + PMD + SonarQube
  - Python: Ruff + Bandit + mypy
  - JS/TS: ESLint + TypeScript strict

### Step 4: CI 编译与集成测试

- **输入**：完整代码库
- **操作**：编译项目 + 运行集成测试（使用 Testcontainers 启动真实依赖）
- **输出**：编译结果 + 测试报告 + 覆盖率
- **判断标准**：编译成功，测试通过率 > 阈值，覆盖率达标
- **工具链**：Testcontainers（真实数据库/消息队列/缓存）

### Step 5: 性能测试

- **输入**：部署的测试环境
- **操作**：运行性能基准测试和负载测试
- **输出**：性能报告（响应时间、吞吐量、资源消耗）
- **判断标准**：关键接口延迟 < SLA，无性能回退

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 小团队 / 快速迭代 | Step 1-3 + Step 4（仅单元测试） | 性能测试开销大，可延后 |
| 新项目初期 | 先配 Step 1，逐步加 Step 2-5 | 避免一次性引入过多工具 |
| 架构稳定的成熟项目 | 全部 5 步 | 投资回报最大化 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[harness-quality-gate-c01]] 质量门禁应覆盖 5 个递进维度——代码格式、架构验证、代码检查、CI 编译、性能测试（待验证 · active）
- [[harness-quality-gate-c02]] ArchUnit 是 Java 架构测试的标准工具，Python/JS 有对应替代（可用 · active）
- [[harness-quality-gate-c03]] 架构质量门禁应扩展为四层体系——从 Lint 到 AI Review（待验证 · active）
- [[harness-quality-gate-c04]] 质量门禁延伸到运行时决策门控——"该不该执行"从布尔开关变成带校准 confidence 的阈值策略，策略函数至少三个输入：校准后概率、错误成本、人工复核成本（待验证 · active）

**说明本页关联的 Claim**

- [[confidence-calibration]] `grounds` 本页：[[harness-quality-gate-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-23：从初始 5 维度线性模型（代码格式→架构验证→代码检查→CI 编译→性能测试）演进为四层嵌套模型（Lint → 架构约束 → 模块化分析 → AI Review），新模型更强调层级递进关系和 AI 辅助层的价值。
- 2026-09-28：从开发期静态门禁（04 月四层模型）延伸到运行时决策门控——注入 Jev 文 + Computer Use 系列八 Claim；页面自 04-23 起首次更新，三条 stale Claims 维持原状态（DevOps 维度无新证据），新增维度为 active。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3
- 2026-12-23：同义词合并——原方法节点 Harness Five-Dimension Quality Gate（harness-five-dimension-quality-gate）讲的是同一件事，并入本节点：别名、章节、Claim 与关联一并迁入

## 实践记录

- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2

## 关联概念

- [[generation-evaluation-separation]] — `implements` 分离原则在"放行与否"这一步的工程化：开发期由 Lint / 架构测试 / AI Review 判，运行时由带 confidence 阈值的决策层判
- [[fitness-functions]] — `implements` 架构验证、性能测试等自动检查落实适应度函数的理念

## 来源日记

- [[2026-04-11-周六]] — Harness 工程质量门禁体系的完整 5 维度设计
- [[2026-04-12-周日]] — 追踪任务延续
- [[2026-04-23-周四]] — Vibe Coding 系列11 深化：四层架构质量门禁、AI 辅助 Review 层
- [[TypeSafe-Jev：可校准的决策原语]] — 生成与门控分离、confidence 阈值作交接点、阈值带错误成本三输入（2026-09-27）
- [[Computer-Use与Browser-Use系列08：Jev与Codex实践]] — 执行器入口的步数/时长/低置信度交回与独立验收器、有 stakes 动作人工确认（2026-09-27）

## 修改记录

- 2026-12-23 14:51｜人工（用户裁决，Claude Code 执行）｜新增关系 harness-quality-gate `contrasts` cybernetics-harness-design-sheet；新增关系 harness-quality-gate `part-of` ai-native-five-layer-pipeline；新增关系 harness-quality-gate `uses` testcontainers｜—｜同义词合并：harness-five-dimension-quality-gate 是 04-13 引入方法类时照着复制出的同一件事，并入 harness-quality-gate；它的 implements harness-engineering 是被名字带偏的错边，不迁入｜校验 d7940c68
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 harness-quality-gate `implements` fitness-functions；新增关系 harness-quality-gate `implements` generation-evaluation-separation；去掉关系 harness-quality-gate `extends` generation-evaluation-separation；去掉关系 harness-quality-gate `part-of` ai-native-five-layer-pipeline｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 ffd96b07
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 harness-quality-gate `contrasts` harness-engineering｜—｜退役关系 [[harness-quality-gate]] `contrasts` [[harness-engineering]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 80d755f1
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 harness-quality-gate `contrasts` cybernetics-harness-design-sheet；去掉关系 harness-quality-gate `uses` testcontainers｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 d61b78a1
