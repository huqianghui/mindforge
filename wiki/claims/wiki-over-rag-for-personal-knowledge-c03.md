---
title: "LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并"
id: wiki-over-rag-for-personal-knowledge-c03
tags:
  - wiki
  - claim
---

### Claim: LLM Wiki（编译式知识）与 RAG（检索式知识）是不同范式，不适合强行合并
- **ID**：wiki-over-rag-for-personal-knowledge-c03
- **关于**：[[wiki-over-rag-for-personal-knowledge]]、[[llm-wiki]]、[[rag-architecture-comparison]]
- **关于关系**：[[llm-wiki]] `grounds` [[wiki-over-rag-for-personal-knowledge]]；[[rag-architecture-comparison]] `contrasts` [[wiki-over-rag-for-personal-knowledge]]
- **来源**：[[2026-04-23-周四]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-23｜支持｜[[2026-04-23-周四]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 LLM Wiki/RAG（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章
- **取代**：[[rag-architecture-comparison-c04]] — 那套把 LLM Wiki 放上 Azure AI Search + 图数据库 + OmniRAG 的合并方案已取消；两者是 contrasts，不是一种包含另一种（2026-12-28 冲突 #12 裁决）

> 原计划将 LLM Wiki 与 RAG 合并为 Azure 企业级方案（Azure AI Search + CosmosDB Gremlin + OmniRAG 路由），实际使用 LLM Wiki 后发现两者本质不同：Wiki 是"编译一次持续维护"（writing a book），RAG 是"每次查询重新检索"（search）。强行合并增加复杂度但未增加核心价值。该方案已取消。

## 修改记录

- 2026-12-23 11:54｜迁移（第 5 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b564d7db
- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜关于关系 wiki-over-rag-for-personal-knowledge `g…→llm-wiki `grounds` wiki-over-rag-for-pe…｜不变｜「关于关系」随边的方向修正一起改：关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 46087065
- 2026-12-25 14:23｜/edge-claims｜关于 wiki-over-rag-for-personal-knowledge、ll…→wiki-over-rag-for-personal-knowledge、ll…；关于关系 llm-wiki `grounds` wiki-over-rag-for-pe…→llm-wiki `grounds` wiki-over-rag-for-pe…｜不变｜边 Claim 归位：编译式与检索式是不同范式（2026-12-25 第三轮，用户确认准则）｜校验 4ae5e499
- 2026-12-28 10:05｜人工（用户裁决，Claude Code 执行）｜新增关系 取代 rag-architecture-comparison-c04｜不变｜冲突 #12 裁决（2026-12-28）：用户确认 LLM Wiki 与 RAG 不适合合并、应为 contrasts；本条取代 rag-architecture-comparison-c04｜校验 6e3f505e
