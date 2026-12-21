---
title: "原子问题（知识原子化）是 PIKE-RAG 最独特的一步——为每个分块生成\"这段话能回答的问题\"，让问句对问句匹配；ICML 2025 消融里换成陈述文本，MuSiQue 准确率 62.6 → 55.2、2WikiMultiHopQA 82.2 → 69.8"
id: pike-rag-c02
tags:
  - wiki
  - claim
---

### Claim: 原子问题（知识原子化）是 PIKE-RAG 最独特的一步——为每个分块生成"这段话能回答的问题"，让问句对问句匹配；ICML 2025 消融里换成陈述文本，MuSiQue 准确率 62.6 → 55.2、2WikiMultiHopQA 82.2 → 69.8
- **ID**：pike-rag-c02
- **关于**：[[pike-rag]]
- **来源**：[[RAG系列04：PIKE-RAG把专业知识写进知识库]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **置信度**：0.8
- **状态**：active
- **证据类型**：实验论文
- **复核**：2026-12-09 核对一致——依据：ICML 2025《From Complex to Atomic: Enhancing Augmented Generation via Knowledge-Aware Dual Rewriting and Reasoning》（PMLR v267，方法名 KAR3）全文 Table 3："Atomizing to questions → Atomizing to plain texts" 一行 2Wiki Acc 69.80、MuSiQue Acc 55.20，完整方法 82.20 / 62.60；GPT-4 下测得

> 用户的问题是问句，文档是陈述句，二者在向量空间里本来不是同一种形态；多跳分解出的子问题又是新的问句。把分块改写成问句，相当于给每一页资料预写一份 FAQ。GraphRAG 索引实体关系，Agentic RAG 索引正文，"问题形态的索引"是 PIKE 独有的。消融表里原文写的是"plain texts"，文章译作"陈述句"。
