---
title: "GSD Five-Step Workflow"
aliases:
  - "GSD 五步开发工作流"
  - "Get Shit Done Workflow"
created: "2026-04-13"
updated: "2026-12-13"
tags:
  - wiki
  - method
  - gsd
  - superpowers
  - workflow
method_type: "workflow"
related_concepts:
  - "[[three-layer-plugin-architecture]]"
  - "[[framework-selection]]"
  - "[[ai-adoption-six-step-evolution]]"
related_methods:
  - "[[ai-native-five-layer-pipeline]]"
  - "[[code-reuse-four-layer-defense]]"
---

# GSD Five-Step Workflow（GSD 五步开发工作流）

## 摘要

GSD（Get Stuff Done）五步工作流是使用 GSD + Superpowers 进行 Vibe Coding 的标准执行流程。五个阶段：Init（初始化）→ Clarify（澄清需求）→ Plan（制定计划）→ Execute（执行编码）→ Verify（验证交付）。配合三级缺陷修复升级机制（L1 自动修复 → L2 针对性调试 → L3 外部协助），确保交付质量。

## 适用条件

- **前置依赖**：GSD 插件已安装、Superpowers 已配置、CLAUDE.md 路由规则已设置
- **适用场景**：L2 级项目（多文件模块，Context 需要管理）
- **不适用场景**：L1 级项目（GSD 是纯开销）；L4 级超大项目（需要手动拆分）

## 步骤

### Step 1: Init（初始化）

- **输入**：项目目录
- **操作**：运行 GSD init，生成项目 Spec 文件和初始 Context
- **输出**：`spec.md` + `.gsd/` 目录结构
- **判断标准**：Spec 文件准确描述项目当前状态

### Step 2: Clarify（澄清需求）

- **输入**：用户需求描述 + 现有 Spec
- **操作**：GSD 引导用户明确需求边界、优先级、验收标准
- **输出**：结构化需求文档，附带验收条件
- **判断标准**：需求无歧义，每条需求都有明确的"完成"定义

### Step 3: Plan（制定计划）

- **输入**：结构化需求 + 现有代码
- **操作**：GSD 生成执行计划——拆分任务、确定顺序、预估影响范围
- **输出**：分步执行计划，每步标注修改文件和预期输出
- **判断标准**：计划覆盖所有需求，步骤间依赖关系清晰

### Step 4: Execute（执行编码）

- **输入**：执行计划
- **操作**：按计划逐步执行编码，每步完成后更新 Spec 状态
- **输出**：代码变更 + 更新后的 Spec
- **判断标准**：每步代码变更通过基础编译，Spec 状态与实际一致

### Step 5: Verify（验证交付）

- **输入**：完成的代码变更
- **操作**：运行 Superpowers verify 流程——测试、code-review、复用检查
- **输出**：验证报告（测试结果 + 审查意见）
- **判断标准**：所有测试通过，无 P0/P1 审查问题

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| Verify 发现 L1 缺陷（格式/lint） | Agent 自动修复，重新 Verify | 自动化处理，无需人工介入 |
| Verify 发现 L2 缺陷（逻辑错误） | 针对性调试，修复后重新 Verify | 需要 Agent 理解上下文做针对性修复 |
| Verify 发现 L3 缺陷（架构问题） | 升级到人工或回到 Step 2 重新 Clarify | Agent 无法独立解决架构级问题 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[gsd-five-step-workflow-c01]] 三层定位——GSD/Superpowers/gstack（可用 · active）
- [[gsd-five-step-workflow-c02]] 必须用 CLAUDE.md 声明式路由消除 skill 匹配歧义（可用 · active）

**说明本页关联的 Claim**

- 本页 `part-of` [[three-layer-plugin-architecture]]：[[gsd-five-step-workflow-c01]]
<!-- CLAIMS:END -->

## 实践记录

<!-- 在实际项目中应用此方法后，记录结果反馈 -->

（暂无实践记录）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、待定 1
- 2026-12-13：/loop-revalidate（Loop⑥）——待定 1（CLAUDE.md 声明式路由，连续两轮无独立实测，建议裁决）

## 关联概念

- [[three-layer-plugin-architecture]] — `part-of` GSD 是三层插件架构里的一层
- [[framework-selection]] — `implements` 框架选型决定是否使用此工作流

## 关联方法

- [[ai-native-five-layer-pipeline]] — `part-of` 五层 Pipeline 是更宏观的流程，GSD 五步对应其 Step 3
- [[code-reuse-four-layer-defense]] — `uses` 四层防线可嵌入 Step 5 Verify 流程

## 来源

- [[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]] — GSD + Superpowers 组合实践
- [[Vibe-Coding系列08：三层插件架构|Vibe Coding系列08]] — 三层架构与定位分析

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 gsd-five-step-workflow `part-of` ai-native-five-layer-pipeline｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 154e8613
- 2026-12-25 13:29｜人工（/edge-claims 确认）｜新增关系 gsd-five-step-workflow `part-of` three-layer-plugin-architecture；去掉关系 gsd-five-step-workflow `uses` three-layer-plugin-architecture｜—｜改类型 uses → part-of，新增关系 [[gsd-five-step-workflow]] `part-of` [[three-layer-plugin-architecture]]：gsd-five-step-workflow-c01｜校验 6a0b9e2c
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 gsd-five-step-workflow `contrasts` ai-adoption-six-step-evolution｜—｜改为候选 [[gsd-five-step-workflow]] `contrasts` [[ai-adoption-six-step-evolution]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e707b1a5
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[gsd-five-step-workflow]] `implements` [[framework-selection]]｜—｜批准关系 [[gsd-five-step-workflow]] `implements` [[framework-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e707b1a5
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[gsd-five-step-workflow]] `uses` [[code-reuse-four-layer-defense]]｜—｜批准关系 [[gsd-five-step-workflow]] `uses` [[code-reuse-four-layer-defense]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e707b1a5
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 gsd-five-step-workflow `contrasts` ai-adoption-six-step-evolution｜—｜退役 [[gsd-five-step-workflow]] `contrasts` [[ai-adoption-six-step-evolution]]：不是二选一，用户判断层面不同：项目操作流程 vs 个人成长阶段，只是都叫 N 步（2026-12-28 /evolve-wiki 逐条确认）｜校验 faa5f7c9
