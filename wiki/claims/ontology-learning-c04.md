---
title: "核验过的本体让每个求解 Agent 都显著变好（+8.2 到 +13.2 分，几乎不增加计算开销）；Agent 自己建的本体从未带来显著改善——编码 Agent 答题时本来就会顺手做一遍 schema 发现，自建本体只是重复这一步"
id: ontology-learning-c04
tags:
  - wiki
  - claim
---

### Claim: 核验过的本体让每个求解 Agent 都显著变好（+8.2 到 +13.2 分，几乎不增加计算开销）；Agent 自己建的本体从未带来显著改善——编码 Agent 答题时本来就会顺手做一遍 schema 发现，自建本体只是重复这一步
- **ID**：ontology-learning-c04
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
- **复核**：2026-12-14 核对——依据：arXiv 2612.10226v1 表 8（5 个求解 Agent × 311 题，配对置换检验：金标准全部显著，自建 −2.4 到 +3.0 全部不显著）、§6（"不给本体"时 100% 先看 schema、95% 以上探查文件与连接键；最好的自动本体只拿回金标准收益的 3%~43%，中位数 31%）

> 求解 Agent 是 Codex 与 Claude Code 配四种模型（GLM-5.3-Flash、DeepSeek-V4.1-Flash、GPT-6.1-sol、Claude Opus 5.5）。金标准起作用的地方是原始数据里没有的运营语义：清洗规则、隐含的指标公式、维度该从哪张查找表取。数据单元来自 BI-Bench、FDABench、RelBench、KramaBench 四个公开源，109 个单元、2,748 个原始文件。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 实验论文→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9f14b63e
