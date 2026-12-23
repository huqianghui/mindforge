---
title: "qmd 与 Foundry IQ 定位不同"
id: rag-architecture-comparison-c01
tags:
  - wiki
  - claim
---

### Claim: qmd 与 Foundry IQ 定位不同
- **ID**：rag-architecture-comparison-c01
- **关于**：[[rag-architecture-comparison]]
- **来源**：[[qmd与Foundry-IQ的RAG能力对比]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/foundry/agents/con](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq)
  - 推断｜2026-04-13｜支持｜[[qmd与Foundry-IQ的RAG能力对比]]
- **复核**：2026-11-07 确认——依据：依据：Foundry IQ 官方说明为知识库 + agentic retrieval https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq ；qmd 为库内工具无外部变化

> qmd = "best search on your own files on your own device"（BM25 + vector + HyDE），Foundry IQ = enterprise agentic retrieval（LLM 驱动查询分解 + 多源并行检索）。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 77b2865f
