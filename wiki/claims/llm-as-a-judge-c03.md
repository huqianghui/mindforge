---
title: "产品层与研究层是两套话语——Rubric Evaluator = LLM Judge + Rubric + Prompt Template + Scoring Logic"
id: llm-as-a-judge-c03
tags:
  - wiki
  - claim
---

### Claim: 产品层与研究层是两套话语——Rubric Evaluator = LLM Judge + Rubric + Prompt Template + Scoring Logic
- **ID**：llm-as-a-judge-c03
- **关于**：[[llm-as-a-judge]]
- **来源**：[[Evaluator概念全景]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Rubric Evaluator LLM Judge

> 研究层（Survey 分类）把 Rubric-based 放在 LLM-as-a-Judge 之下（judge 的一种策略配置）；产品层（Azure AI Foundry）把 Rubric Evaluator 作为打包组件直接调用——内部就是 LLM judge 对加权维度逐维打 1~5 分并给理由，加权平均后归一化到 0~1，Foundry 把它作为 Agent 评估推荐主指标。两种画法都对，只是抽象层次不同。基于 Foundry 官方文档核对。
