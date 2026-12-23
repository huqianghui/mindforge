---
title: "作者自己说\"不是所有图增强 RAG 都该 lazy\"，三条理由是判断而非实验结论；第三条\"为查询预先抽取论断和主题\"的前提是先知道哪些值得抽，专家本体恰好给出这个答案"
id: graphrag-c06
tags:
  - wiki
  - claim
---

### Claim: 作者自己说"不是所有图增强 RAG 都该 lazy"，三条理由是判断而非实验结论；第三条"为查询预先抽取论断和主题"的前提是先知道哪些值得抽，专家本体恰好给出这个答案
- **ID**：graphrag-c06
- **关于**：[[graphrag]]
- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **最近核实**：2026-12-03
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-03｜支持｜[[GraphRAG系列02：LazyGraphRAG与本体先行]]
  - 官方文档｜2026-12-03｜支持｜[LazyGraphRAG: Setting a new standard for quality and cost](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)

> 博客原文三条：实体、关系与社区摘要组成的索引有问答以外的价值（可当报告阅读分享）；这种索引配上 Lazy 式查询，"is likely to achieve better results than LazyGraphRAG alone"；专门为 Lazy 式查询设计的新索引（"pre-emptive claim and topic extraction"）"is likely to achieve the best possible results"。用词是 we believe / likely to。对应到本体先行：按本体填好的图本身是可浏览、可审核的资产；"本体约束抽取 + 查询时按需深入"可以组合；要抽哪些论断，在客户场景里就是专家定义过的那些关系。最后这一步是文章作者的推论，原文没有提本体，置信度据此压低。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.45→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c1d99d7e
