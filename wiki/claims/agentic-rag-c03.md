---
title: "普通 agent 式多跳方法（Self-Ask、IRCoT、Iter-RetGen）的分解器不知道库里有什么，子问题常常落空；MuSiQue 上几种方法准确率在 49~56 之间，彼此接近"
id: agentic-rag-c03
tags:
  - wiki
  - claim
---

### Claim: 普通 agent 式多跳方法（Self-Ask、IRCoT、Iter-RetGen）的分解器不知道库里有什么，子问题常常落空；MuSiQue 上几种方法准确率在 49~56 之间，彼此接近
- **ID**：agentic-rag-c03
- **关于**：[[agentic-rag]]、[[pike-rag]]
- **关于关系**：[[pike-rag]] `extends` [[agentic-rag]]
- **来源**：[[RAG系列04：PIKE-RAG把专业知识写进知识库]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.75
- **状态**：active
- **证据类型**：实验论文
- **复核**：2026-12-09 核对一致——依据：ICML 2025 KAR3 论文 Table 1（GPT-4，MuSiQue Acc）：IRCoT 49.20、Self-Ask w/ R. 51.40、Iter-RetGen 55.60，Naive RAG 44.40
- **限定**：[[rag-architecture-comparison-c05]] — 三种 agent 式多跳方法在 MuSiQue 上分数接近，增量来自知识侧而不是更会分解（对方已据此收窄，原为冲突 #11）

> 分解、反思这些能力 agent 式方法都有，提出的子问题却是"库里可能没有"的，检索落空再分解再落空，每一跳还会撞上基础 RAG 的切分与术语失败。把分解和知识侧的原子问题库耦合起来的 KAR3 到 62.6（见 [[pike-rag]]）——增量来自知识侧，不来自更会分解。
