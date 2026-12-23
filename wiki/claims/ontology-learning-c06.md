---
title: "从企业原始数据建三层本体，通用编码 Agent（Codex、Claude Code）全面胜过专用构建工具（Auto Ontology、OGDA）——它们先用代码给数据做画像、再程序化生成、最后反复自检；但最好的客观分也只有约 0.59，异构数据湖最难"
id: ontology-learning-c06
tags:
  - wiki
  - claim
---

### Claim: 从企业原始数据建三层本体，通用编码 Agent（Codex、Claude Code）全面胜过专用构建工具（Auto Ontology、OGDA）——它们先用代码给数据做画像、再程序化生成、最后反复自检；但最好的客观分也只有约 0.59，异构数据湖最难
- **ID**：ontology-learning-c06
- **关于**：[[ontology-learning]]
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
- **复核**：2026-12-14 核对——依据：arXiv 2612.10226v1 表 6、表 7 与 §5：客观平均 Claude Code + Claude Opus 5.5 0.588、Codex + GPT-6.1-sol 0.571，OGDA 最好 0.324、Auto Ontology 约 0.25；专用工具 O 层 0.08~0.11；KramaBench 上所有工具客观分 0.05~0.27；开源权重模型配编码 Agent 每单元约 0.5 美元

> 评分不按名字匹配，而是把每条声明锚定到"哪个原始文件的哪一列"，再算 S 层 5 项、M 层 3 项、O 层 3 项共 11 项指标，另有两个 LLM 评委按覆盖率打主观分。专用工具是开环流水线，整类构件缺失（派生指标、条件映射、值约束、层级）。OGDA 出自评测作者团队之前的工作，却排在编码 Agent 后面。Auto Ontology 覆盖原始列广、成本最低，概念绑定和 S 层语义弱；它的 README 也说名字里的 Auto 只管初稿，业务逻辑要专家修改和认证。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 实验论文→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ae4cf0bf
