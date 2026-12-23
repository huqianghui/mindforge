---
title: "Figma 与 Pencil 是分工不是替代——团队协作、精细视觉和设计系统维护留在 Figma，AI 快速出原型和\"设计到代码\"交给 Pencil，Claude Code 同时连两边的 MCP 做设计资产的双向流转"
id: ai-native-design-tools-c04
tags:
  - wiki
  - claim
---

### Claim: Figma 与 Pencil 是分工不是替代——团队协作、精细视觉和设计系统维护留在 Figma，AI 快速出原型和"设计到代码"交给 Pencil，Claude Code 同时连两边的 MCP 做设计资产的双向流转
- **ID**：ai-native-design-tools-c04
- **关于**：[[ai-native-design-tools]]、[[model-context-protocol]]
- **关于关系**：[[ai-native-design-tools]] `uses` [[model-context-protocol]]
- **来源**：[[Pencil设计工具上手指南]]
- **首次出现**：2026-03-17
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-03-17｜支持｜[[Pencil设计工具上手指南]]

> Figma 是人主导设计、AI 辅助（插件加 Figma MCP），文件在云端；Pencil 是 AI 生成设计、人微调，文件是本地加密的 `.pen`，只能经 MCP 读写，内置设计到 React 的链路。配合方式：Figma 做品牌视觉、复杂交互和团队评审；从 Figma 取关键组件的设计上下文，在 Pencil 里重建，再用 AI 批量生成页面变体；Claude Code 作为桥同时连接两个 MCP。一个副作用是 `.pen` 是加密格式，普通文本工具打不开，版本管理和审阅只能经过 Pencil 本身。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 53b04d8a
