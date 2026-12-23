---
title: "Fabric IQ 与 Foundry IQ 互补"
id: rag-architecture-comparison-c02
tags:
  - wiki
  - claim
---

### Claim: Fabric IQ 与 Foundry IQ 互补
- **ID**：rag-architecture-comparison-c02
- **关于**：[[rag-architecture-comparison]]、[[fabric-iq]]、[[microsoft-iq]]
- **关于关系**：[[fabric-iq]] `part-of` [[microsoft-iq]]
- **来源**：[[qmd与Foundry-IQ的RAG能力对比]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/fabric/iq/overview](https://learn.microsoft.com/en-us/fabric/iq/overview)
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/azure/foundry/agents/con](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq)
  - 推断｜2026-04-13｜支持｜[[qmd与Foundry-IQ的RAG能力对比]]
- **复核**：2026-11-07 确认——依据：依据：Fabric IQ 为语义层（ontology/graph/data agent），Foundry IQ 做检索 https://learn.microsoft.com/en-us/fabric/iq/overview 与 https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq ；官方还给出把 ontology 暴露为 Foundry IQ knowledge source 的互补用法

> Fabric IQ 定义数据含义（ontology + graph），Foundry IQ 检索与合成答案。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4df04294
- 2026-12-23 22:26｜人工（用户裁决，Claude Code 执行）｜关于 rag-architecture-comparison、fabric-iq→rag-architecture-comparison、fabric-iq、m…；关于关系 fabric-iq `part-of` rag-architecture-co…→fabric-iq `part-of` microsoft-iq｜不变｜关于关系随边改为 fabric-iq part-of microsoft-iq（用户裁决：Fabric IQ 不是 RAG 的组成部分）｜校验 a8c5a516
