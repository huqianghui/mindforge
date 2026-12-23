---
title: "Agentic RAG 有 Router 与 Multi-Agent 两种结构；Router 是让多种 RAG 共存最务实的方式，Multi-Agent 的代价是每问多次模型调用、延迟取最慢的一路，以及 Agent 以谁的身份访问业务系统、怎么观测"
id: agentic-rag-c01
tags:
  - wiki
  - claim
---

### Claim: Agentic RAG 有 Router 与 Multi-Agent 两种结构；Router 是让多种 RAG 共存最务实的方式，Multi-Agent 的代价是每问多次模型调用、延迟取最慢的一路，以及 Agent 以谁的身份访问业务系统、怎么观测
- **ID**：agentic-rag-c01
- **关于**：[[agentic-rag]]
- **来源**：[[RAG系列01：基础RAG的三个前提]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-08｜支持｜[[RAG系列01：基础RAG的三个前提]]

> Router：判断问题类型、改写查询、决定去哪个知识库，检索失败就换路再试。Multi-Agent：规划、执行、合成三类 Agent，Web 搜索、协作工具、业务系统都可以当检索源。结构划分可参考 Weaviate 的 What Is Agentic RAG。身份与观测是 Multi-Agent 必须先解决的问题，和 agent 身份、出站治理同一类（见 [[agent-platform]]）。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c7543e55
