---
title: "Azure AI Search 的 Agentic Retrieval 以查询规划与并行子查询为核心——文档内深读与中途压缩要自己补，有界多轮规划已在预览中出现"
id: rag-architecture-comparison-c07
tags:
  - wiki
  - claim
---

### Claim: Azure AI Search 的 Agentic Retrieval 以查询规划与并行子查询为核心——文档内深读与中途压缩要自己补，有界多轮规划已在预览中出现
- **ID**：rag-architecture-comparison-c07
- **关于**：[[rag-architecture-comparison]]、[[agentic-rag]]
- **来源**：[[2026-05-28-AgenticRAG]]
- **首次出现**：2026-05-28
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-05-28｜支持｜[[2026-05-28-AgenticRAG]]
  - 官方文档｜2026-12-28｜限定｜[Agentic Retrieval Overview](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview)｜更名 Foundry IQ（Azure AI Search）；REST 2026-10-01 为 GA；查询规划与并行子查询仍是核心
  - 官方文档｜2026-12-28｜支持｜[Use Microsoft Retriever 1](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-use-microsoft-retriever)｜支持修订后的新标题（原记为反对旧标题）：预览功能已含多轮后续规划、迭代上限与 maxRuntimeInSeconds 运行时限，"有界循环要靠外部编排"不再绝对
- **复核**：2026-12-28 修订——依据：[Agentic Retrieval Overview](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview)、[Use Microsoft Retriever 1](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-use-microsoft-retriever)

> **原论断**：Azure AI Search 的 Agentic Retrieval 只落地了论文里的查询规划与并行子查询——文档内深读、中途压缩、有界循环要自己用编排层补
>
> **修订说明（2026-12-28 修订）**：原来说产品只落地了查询规划和并行子查询，有界循环要外部补；现在官方文档显示预览的 Microsoft Retriever 1 已有多轮后续规划与迭代、运行时限，所以"有界循环"一项不再成立，另两项（文档内深读、中途压缩）保留为"未读到官方支持"。
>
> 以下为原记录：
>
> 按 2026-05 读论文时的对照：LLM 查询规划（问题拆解）和多子查询并行检索是 Agentic Retrieval 原生内置的；Find / Open 这种文档内动态定位与翻页要用 Function Calling 加 Blob 读取自己做（产品返回的是段落）；Summarize 只有对话历史摘要，没有任务中途压缩；"最多 15 轮"的有界循环，2026-05 读论文时要靠外部编排（Copilot agent 或 Semantic Kernel）；2026-12 起预览中的 Microsoft Retriever 1 已有多轮后续规划、迭代上限和运行时限（maxRuntimeInSeconds），GA 的 low / medium 档位是否多轮未核。论文与产品可以看作同一方向的研究与产品两条线，产品先落地了召回侧。这是产品功能对照，该产品现名 Foundry IQ（Azure AI Search）的 agentic retrieval，REST 2026-10-01 已 GA，另有预览的 Microsoft Retriever 1；2026-12-28 核对时补上了有界多轮规划（预览），文档内翻页与任务中途压缩未在官方页面读到。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.55→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5f013f37
- 2026-12-28 16:57｜/revalidate｜论断 Azure AI Search 的 Agentic Retrieval 只落地…→Azure AI Search 的 Agentic Retrieval 以查询…；最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Agentic Retrieval Ov…；新增证据 官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：产品已更名 Foundry IQ（Azure AI Search）并于 2026-10-01 GA；预览中的 Microsoft Retriever 1 已有带迭代上限与运行时限的多轮规划，"有界循环要自己补"不再成立；文档内翻页深读与中途压缩本轮没在官方页面里读到。｜校验 eee3ca68
