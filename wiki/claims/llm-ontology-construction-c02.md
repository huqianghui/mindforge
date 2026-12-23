---
title: "本体好坏要看它让同一个 Agent 答得准多少，并单独看有没有把 Agent 带偏——这是 OntologyBench 的评测设计，NVIDIA Auto Ontology 的 README 也持同一立场（名字里的 Auto 只管初稿，业务逻辑要专家修改和认证）"
id: llm-ontology-construction-c02
tags:
  - wiki
  - claim
---

### Claim: 本体好坏要看它让同一个 Agent 答得准多少，并单独看有没有把 Agent 带偏——这是 OntologyBench 的评测设计，NVIDIA Auto Ontology 的 README 也持同一立场（名字里的 Auto 只管初稿，业务逻辑要专家修改和认证）
- **ID**：llm-ontology-construction-c02
- **关于**：[[llm-ontology-construction]]、[[ontology-learning]]
- **来源**：[[2026-12-14-LLM能把本体建到哪一步]]
- **首次出现**：2026-12-14
- **最近更新**：2026-12-15
- **最近核实**：2026-12-14
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-14｜支持｜[[2026-12-14-LLM能把本体建到哪一步]]
  - 实验论文｜2026-12-14｜支持｜[OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data](https://arxiv.org/abs/2612.10226)｜论文原文；阅读笔记见来源
- **复核**：2026-12-14 核对——依据：arXiv 2612.10226v1 §4.2（沙箱隔离、去掉标注元数据防泄题、按源基准官方指标评分）；github.com/NVIDIA/auto-ontology README："The Auto in the name covers the first draft. Expert edits and certification remain essential"、"Judge an ontology by the lift it gives agent answers over the same agent without it"

> 七步做法是笔记作者综合两篇论文与相关基准给出的，尚无自己的实践记录；阈值（连接精确率 0.8、客观分 0.5）来自 OntologyBench 的强求解 Agent，换场景要重新测。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 实验论文 + 官方文档→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 96ebf8c9
