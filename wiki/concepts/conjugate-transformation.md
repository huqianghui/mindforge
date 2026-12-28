---
title: "共轭变换（Conjugate Transformation）"
created: "2026-04-17"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - cybernetics
  - control-theory
  - representation
  - harness-engineering
aliases:
  - "共轭变换"
  - "Conjugate Transformation"
  - "Conjugate Transform"
related:
  - "[[context-engineering]]"
  - "[[cybernetics-agent-design]]"
  - "[[harness-engineering]]"
  - "[[negative-feedback]]"
  - "[[global-workspace-llm]]"
  - "[[cybernetics-harness-design-sheet]]"
---

# 共轭变换（Conjugate Transformation）

## 摘要

共轭变换是控制论中"最深刻的概念之一"：把一个在原始空间中难以解决的问题，变换到另一个空间中去解决，再变换回来。在 AI Agent 设计中，共轭变换对应 Harness 的表示层（Representation Layer）设计——L 将世界编码为模型输入，L⁻¹ 将模型输出解码为世界动作。

核心洞察：如果 Agent 很"聪明"但做不对事，90% 是共轭变换设计错了——不是推理问题，是表示问题。方法论原则：先设计 L（共轭变换），再写 prompt。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[conjugate-transformation-c01]] Agent 失败的首要原因是表示错误而非推理错误（待验证 · active）
- [[conjugate-transformation-c02]] 四种常见变换类型对应不同任务需求（待验证 · active）
- [[conjugate-transformation-c03]] 共轭变换是正交设计维度而非单一层级（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[cybernetics-harness-design-sheet-c02]] 先设计 L（共轭变换），再写 prompt（待验证 · active）

**说明本页关联的 Claim**

- 本页 `grounds` [[cybernetics-harness-design-sheet]]：[[cybernetics-harness-design-sheet-c02]]
- 本页 `part-of` [[cybernetics-agent-design]]：[[conjugate-transformation-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-17：首次从控制论视角定义共轭变换在 Agent 设计中的角色。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3

## 关联概念

- [[cybernetics-agent-design]] — `part-of` 共轭变换是控制论三大机制之一
- [[context-engineering]] — `implements` Context Engineering 的核心工作就是设计共轭变换（候选）
- [[harness-engineering]] — `grounds` 表示层设计是 Harness 工程的关键环节
- [[negative-feedback]] — `uses` 负反馈的 error 计算依赖正确的表示（共轭变换）（候选）
- [[global-workspace-llm]] — `contrasts` 共轭变换在表示层外部做投影设计，J-lens 在模型内部读出表示的输出投影——同为"换基读表示"思路（候选）

## 关联方法

- [[cybernetics-harness-design-sheet]] — `grounds` 设计表先设计 L（共轭变换）再写 prompt

## 来源日记

- [[控制论与科学方法论]] — Section 3.2 共轭变换的完整定义与工程映射

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 conjugate-transformation `part-of` cybernetics-agent-design｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 929a5ccd
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 conjugate-transformation `contrasts` global-workspace-llm｜—｜改为候选 [[conjugate-transformation]] `contrasts` [[global-workspace-llm]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 fc3d12e0
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 conjugate-transformation `grounds` harness-engineering｜—｜改为候选 [[conjugate-transformation]] `grounds` [[harness-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8e3a7c50
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 conjugate-transformation `implements` context-engineering｜—｜改为候选 [[conjugate-transformation]] `implements` [[context-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d7b7bad5
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 conjugate-transformation `uses` negative-feedback｜—｜改为候选 [[conjugate-transformation]] `uses` [[negative-feedback]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8306adc7
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜批准关系 conjugate-transformation `grounds` harness-engineering｜—｜批准关系 [[conjugate-transformation]] `grounds` [[harness-engineering]]：共轭变换是 harness 表示层（编码世界、解码动作）的理论依据，理论层支撑工程层（2026-12-28 /evolve-wiki 逐条确认）｜校验 dd439e27
