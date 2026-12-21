---
title: "Framework Selection"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - vibe-coding
  - framework
  - gsd
  - superpowers
aliases:
  - "Vibe Coding 框架选型"
related:
  - "[[three-layer-plugin-architecture]]"
  - "[[agent-framework]]"
---

# Framework Selection

## 摘要

Vibe Coding 框架选型的核心原则：规范驱动框架（GSD/SpecKit/OpenSpec）解决"做什么"，方法论框架（Superpowers）解决"怎么做"——两者互补不可互替。GSD/SpecKit/OpenSpec 功能高度重叠只能三选一。项目复杂度应按"需要同时保持在 Context 中的关联信息量"而非代码行数来定级。

## Claims

### Claim: 规范驱动与方法论框架互补不可互替
- **ID**：framework-selection-c01
- **来源**：[[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者的框架实践结论，库内 wiki/methods/gsd-project-scale-selection.md 无矛盾；库内无矛盾（grep wiki/Notes/paper 关键词，未见相反表述）

> 规范驱动（GSD/SpecKit/OpenSpec）解决"做什么"，方法论（Superpowers）解决"怎么做"。

### Claim: GSD/SpecKit/OpenSpec 建议三选一——经验建议而非产品限制
- **ID**：framework-selection-c02
- **来源**：[[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.55
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 降级——依据：Spec Kit 官方 README 已把 SDD 作为可选流程之一，另有 bug fixing 等独立入口 https://github.com/github/spec-kit

> **现行结论（2026-11-07 降级）**：「只能三选一」是作者建议而非产品限制，且 Spec Kit 现在是可组合 primitives；降为经验建议
>
> 以下为原记录：
> 三者功能高度重叠（都管"做什么"），Superpowers 管"怎么做"几乎必选搭配。

### Claim: 项目复杂度应按 Context 信息量而非代码行数定级
- **ID**：framework-selection-c03
- **来源**：[[Vibe-Coding系列06：GSD项目规模分级|Vibe Coding系列06]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者的框架实践结论，库内 wiki/methods/gsd-project-scale-selection.md 无矛盾；库内无矛盾（grep wiki/Notes/paper 关键词，未见相反表述）

> 50 行 LangGraph 编排文件可能比 500 行 CRUD 更复杂。

### Claim: L1 项目不存在 Context Rot，GSD 是纯开销
- **ID**：framework-selection-c04
- **来源**：[[Vibe-Coding系列06：GSD项目规模分级|Vibe Coding系列06]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者的框架实践结论，库内 wiki/methods/gsd-project-scale-selection.md 无矛盾；库内无矛盾（grep wiki/Notes/paper 关键词，未见相反表述）

> 单文件/脚本级项目应跳过 GSD 直接执行。

### Claim: L2 项目是 GSD 的"甜蜜点"
- **ID**：framework-selection-c05
- **来源**：[[Vibe-Coding系列06：GSD项目规模分级|Vibe Coding系列06]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者的框架实践结论，库内 wiki/methods/gsd-project-scale-selection.md 无矛盾；库内无矛盾（grep wiki/Notes/paper 关键词，未见相反表述）

> 项目足够复杂需要结构化，但又没复杂到触发 Context 上限。

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 4

## 关联概念

- [[three-layer-plugin-architecture]] — `produces` 框架选型的三层架构方案
- [[agent-framework]] — `contrasts` 同名不同物：Vibe Coding 方法论框架

## 来源日记

- [[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]] — 框架选型分析
- [[Vibe-Coding系列06：GSD项目规模分级|Vibe Coding系列06]] — 项目复杂度分级
