---
title: "Four-Layer Architecture Quality Gate"
aliases:
  - "四层架构质量门禁"
  - "Lint → Constraint → Analysis → AI Review"
created: "2026-04-23"
updated: "2026-11-07"
tags:
  - wiki
  - method
  - architecture
  - quality
  - vibe-coding
method_type: "layered-strategy"
related_concepts:
  - "[[architecture-testing]]"
  - "[[fitness-functions]]"
  - "[[harness-quality-gate]]"
related_methods:
---

# Four-Layer Architecture Quality Gate（四层架构质量门禁）

## 摘要

在 Vibe Coding 时代，AI Agent 高速生成代码加速了架构腐蚀。本方法将架构质量保障组织为四层递进门禁，从基础格式到 AI 语义审查逐层递进。相比原有五维线性模型，四层模型更强调层级嵌套关系和 AI 辅助层的价值。适用于使用 Harness CI pipeline 的多语言项目。

## 适用条件

- **前置依赖**：项目已有 CI pipeline（Harness/GitHub Actions/GitLab CI）；项目使用 Java/TypeScript/Python 之一
- **适用场景**：AI Agent 辅助编码项目；微服务架构需要架构约束；存量项目渐进治理
- **不适用场景**：单文件脚本；无 CI 的个人项目

## 步骤

### Step 1: Layer 1 — 代码格式与 Lint

- **输入**：代码变更（commit / PR）
- **操作**：通过 pre-commit hook + CI step 执行格式化和基础静态分析
- **输出**：格式统一、风格一致的代码
- **判断标准**：零 lint error
- **工具**：Java（Checkstyle/SpotBugs/PMD）、TypeScript（ESLint/Biome/Prettier）、Python（Ruff/mypy）

### Step 2: Layer 2 — 架构约束执行

- **输入**：通过 Layer 1 的代码
- **操作**：执行架构规则检查——分层约束、包依赖、循环检测、命名规范
- **输出**：架构违规报告
- **判断标准**：零架构违规（或 Ratchets 模式下无新增违规）
- **工具**：Java（ArchUnit/Taikai）、TypeScript（ArchUnitTS/dependency-cruiser/Sheriff）、Python（PyTestArch/Tach）、跨语言（Semgrep/Baseline MCP Server）

### Step 3: Layer 3 — 模块化与复用分析

- **输入**：通过 Layer 2 的代码
- **操作**：分析耦合度、内聚度、代码重复率、时间耦合
- **输出**：模块化健康指标
- **判断标准**：重复率 < 5%（jscpd）、LCOM 内聚度 < 阈值、无新增时间耦合
- **工具**：重复检测（jscpd/PMD CPD/SonarQube）、内聚度（ArchUnitTS LCOM）、行为分析（Code Maat/CodeScene）

### Step 4: Layer 4 — AI 辅助 Review

- **输入**：通过 Layer 3 的代码
- **操作**：用 LLM 理解代码语义结构，自动发现架构问题和重构建议
- **输出**：语义级架构 Review 报告
- **判断标准**：无高优先级架构建议未处理
- **工具**：Claude Code 生态（oh-my-claudecode architect/code-reviewer/simplify）、AI PR Review（PR-Agent/ai-pr-review/Tanagram）、AI IDE（Cursor BugBot/Augment Code）

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 存量项目有大量历史违规 | Layer 2 使用 Ratchets 棘轮模式 | 只禁新增违规，允许现有违规渐进修复 |
| AI Agent 生成代码 | 增加 Baseline MCP Server | Agent 生成时即查询架构规则，"生成时即遵守" |
| 多语言 monorepo | Layer 2 用 Semgrep 替代语言专用工具 | Semgrep 支持 30+ 语言的 AST 规则 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
（本页暂无以它为主页面的 Claim）

**也关于本页的 Claim**（主页面在别处）

- [[architecture-testing-c03]] 完整架构质量体系需要四层协作——从格式到约束到分析到 AI Review（待验证 · active）

**说明本页关联的 Claim**

- 本页 `implements` [[architecture-testing]]：[[architecture-testing-c03]]
<!-- CLAIMS:END -->

## 实践记录

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 1

## 关联概念

- [[architecture-testing]] — `implements` 本方法的 Layer 2 实施架构测试
- [[fitness-functions]] — `implements` 各层的自动化检查即是适应度函数
- [[harness-quality-gate]] — `extends` 将五维线性模型深化为四层递进模型，增加 AI Review 层

## 关联方法


## 来源

- [[Vibe-Coding系列11：架构测试全景]] — 四层门禁完整设计

## 修改记录

- 2026-12-23 14:51｜人工（用户裁决，Claude Code 执行）｜去掉关系 four-layer-architecture-quality-gate `extends` harness-five-dimension-quality-gate｜—｜同义词合并：harness-five-dimension-quality-gate 是 04-13 引入方法类时照着复制出的同一件事，并入 harness-quality-gate；它的 implements harness-engineering 是被名字带偏的错边，不迁入｜校验 e06eb52e
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 four-layer-architecture-quality-gate `extends` harness-quality-gate｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 e06eb52e
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[four-layer-architecture-quality-gate]] `implements` [[fitness-functions]]｜—｜批准关系 [[four-layer-architecture-quality-gate]] `implements` [[fitness-functions]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e06eb52e
