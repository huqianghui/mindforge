---
title: "Rubric 是 judge 的配置而非 judge 本身——换 rubric 即得到不同评估器"
id: rubric-c03
tags:
  - wiki
  - claim
---

### Claim: Rubric 是 judge 的配置而非 judge 本身——换 rubric 即得到不同评估器
- **ID**：rubric-c03
- **关于**：[[rubric]]、[[llm-as-a-judge]]
- **关于关系**：[[rubric]] `constrains` [[llm-as-a-judge]]
- **来源**：[[Evaluator概念全景]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-03｜支持｜[[Evaluator概念全景]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Rubric judge 配置

> 三层正交模型下 rubric 位于 Layer 3（评什么），与 Layer 1 Judge（谁评）独立：GPT-5 + 客服 rubric 和 GPT-5 + 医疗 rubric 是两个不同的评估器，judge 未变；反过来 GPT judge 换人工 judge，rubric 可原样复用。把 rubric 当成 judge 的一种（"rubric evaluator 是一种 judge"）是产品层打包话语，研究层它是配置项。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 476c4069
