---
title: "Azure AI Search 的 Agentic Retrieval 只落地了论文里的查询规划与并行子查询——文档内深读、中途压缩、有界循环要自己用编排层补"
id: rag-architecture-comparison-c07
tags:
  - wiki
  - claim
---

### Claim: Azure AI Search 的 Agentic Retrieval 只落地了论文里的查询规划与并行子查询——文档内深读、中途压缩、有界循环要自己用编排层补
- **ID**：rag-architecture-comparison-c07
- **关于**：[[rag-architecture-comparison]]、[[agentic-rag]]
- **来源**：[[2026-05-28-AgenticRAG]]
- **首次出现**：2026-05-28
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-05-28｜支持｜[[2026-05-28-AgenticRAG]]

> 按 2026-05 读论文时的对照：LLM 查询规划（问题拆解）和多子查询并行检索是 Agentic Retrieval 原生内置的；Find / Open 这种文档内动态定位与翻页要用 Function Calling 加 Blob 读取自己做（产品返回的是段落）；Summarize 只有对话历史摘要，没有任务中途压缩；"最多 15 轮"的有界循环要靠外部编排（Copilot agent 或 Semantic Kernel）。论文与产品可以看作同一方向的研究与产品两条线，产品先落地了召回侧。这是产品功能对照，Agentic Retrieval 之后的版本可能已补上部分能力，引用前要按官方文档复核。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.55→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5f013f37
