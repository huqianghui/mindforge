---
title: "多 agent 框架比的不是协作抽象，而是生产运行时能力——LangGraph 赢在持久化 checkpoint、类型化状态、human-in-the-loop 与可观测性，AutoGen 输在 API 动荡"
id: agent-framework-c02
tags:
  - wiki
  - claim
---

### Claim: 多 agent 框架比的不是协作抽象，而是生产运行时能力——LangGraph 赢在持久化 checkpoint、类型化状态、human-in-the-loop 与可观测性，AutoGen 输在 API 动荡
- **ID**：agent-framework-c02
- **关于**：[[agent-framework]]
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-16｜支持｜[[Graph-Engineering的三重含义]]

> AutoGen 与 LangGraph 都能表达图（fan-in / fan-out、条件路由），分野在别处：AutoGen 以对话为中心、适合路径未知的探索，但经历 v0.2 → v0.4 破坏性重写、AG2 社区分叉、最终与 Semantic Kernel 一起并入 Microsoft Agent Framework，生产用户信任被消耗；LangGraph 赢在四件与图本身无关的事——checkpoint 持久化（中断线程可断点恢复、挂起不耗资源）、类型化状态、human-in-the-loop 一等公民、LangSmith 可观测性，加上 1.0 的 API 稳定承诺。教训：图好画，图的运维才是护城河。这些"运行时味道"的能力在 framework 里仍是**逻辑**——checkpoint 的格式与时机；存储高可用、进程被杀后谁拉起仍归 [[agent-runtime]]（见上一条）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2e6cad5a
