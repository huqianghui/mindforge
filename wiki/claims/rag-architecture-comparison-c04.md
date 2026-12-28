---
title: "Azure 企业级 LLM Wiki 架构——AI Search 做语义检索、图这一层改用 Fabric 里的 Graph、OmniRAG 路由"
id: rag-architecture-comparison-c04
tags:
  - wiki
  - claim
---

### Claim: Azure 企业级 LLM Wiki 架构——AI Search 做语义检索、图这一层改用 Fabric 里的 Graph、OmniRAG 路由
- **ID**：rag-architecture-comparison-c04
- **关于**：[[rag-architecture-comparison]]、[[llm-wiki]]
- **来源**：[[2026-04-12-周日]]
- **首次出现**：2026-04-12
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：待验证
- **置信度**：0.5
- **状态**：outdated
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜旁证｜[Azure Cosmos DB for Apache Gremlin](https://learn.microsoft.com/en-us/azure/cosmos-db/gremlin)｜只支撑组件本身，不支撑判断
  - 官方文档｜2026-11-24｜旁证｜[Gremlin limits](https://learn.microsoft.com/en-us/azure/cosmos-db/gremlin/limits)｜只支撑组件本身，不支撑判断
  - 推断｜2026-04-12｜支持｜[[2026-04-12-周日]]
- **复核**：2026-11-24 降级——依据：[Azure Cosmos DB for Apache Gremlin](https://learn.microsoft.com/en-us/azure/cosmos-db/gremlin) 仍在维护，但 [Gremlin limits](https://learn.microsoft.com/en-us/azure/cosmos-db/gremlin/limits) 页提示新建 OLAP 图或迁移 Gremlin 应用时考虑 Graph in Microsoft Fabric；OmniRAG 的官方说明与成本数字本轮未核到

> **原论断**：Azure 企业级 LLM Wiki 架构——AI Search + CosmosDB Gremlin + OmniRAG 路由
>
> **修订说明（2026-11-24 降级）**：这套分工（AI Search 做语义检索、图数据库做关系遍历、复合查询先缩范围再精排）作为思路仍成立，但图这一层的产品选择变了——微软在 Gremlin 文档里把新的图分析与迁移需求引向 Fabric 里的 Graph（与 [[enterprise-ontology]] 里"Fabric IQ Graph 是 LPG 引擎"一条一致）。下面每月约 80~115 美元的成本是 2026-04 的估算，未按当前价格核实，不要直接引用。单一旧来源，置信度降到 0.4。
>
> 原记录：基于 Karpathy LLM Wiki 概念的 Azure 企业级方案：AI Search 做搜索主体（BM25 + Vector + 语义重排），CosmosDB Gremlin API 做 Entity/Relationship 存储与遍历（对应 Obsidian Graph View/Backlinks）。OmniRAG 路由——语义查询走 AI Search，关系查询走 Gremlin 图遍历，复合查询先图遍历缩小范围再 AI Search 精排。小规模成本 ~$80-115/月（AI Search Basic + CosmosDB Serverless）。

> 2026-12-23 合并重复 Claim：llm-wiki-c01 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/旁证、官方文档/旁证、推断/支持｜等级 （无）→待验证；置信度 0.4→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f5fa2b3d
- 2026-12-23 13:07｜Claude Code（合并重复）｜引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 452c0e27
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Azure 企业级 LLM Wiki 架构——AI Search + Cosm…→Azure 企业级 LLM Wiki 架构——AI Search 做语义检索、…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 9dd6f165
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→llm-wiki `is-a` rag-architecture-compar…｜不变｜边 Claim 归位：论断说明 [[llm-wiki]] `is-a` [[rag-architecture-comparison]]（2026-12-25 用户确认按预判写回）｜校验 be0961fd
- 2026-12-28 10:05｜人工（用户裁决，Claude Code 执行）｜关于关系 llm-wiki `is-a` rag-architecture-compar…→（删）｜状态 active→outdated｜冲突 #12 裁决（2026-12-28）：LLM Wiki 与 RAG 不适合合并，两者是 contrasts；本条描述的合并方案已取消，由 wiki-over-rag-for-personal-knowledge-c03 取代；llm-wiki is-a rag-architecture-comparison 一并去掉｜校验 9219fc1a
