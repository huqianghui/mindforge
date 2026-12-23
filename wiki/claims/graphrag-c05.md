---
title: "LazyGraphRAG 的\"全面胜出\"量的是全面性、多样性、对读者的帮助，由 LLM 两两打分，不衡量事实准确率——不能直接搬到要求答案准确的专业场景"
id: graphrag-c05
tags:
  - wiki
  - claim
---

### Claim: LazyGraphRAG 的"全面胜出"量的是全面性、多样性、对读者的帮助，由 LLM 两两打分，不衡量事实准确率——不能直接搬到要求答案准确的专业场景
- **ID**：graphrag-c05
- **关于**：[[graphrag]]
- **来源**：[[GraphRAG系列02：LazyGraphRAG与本体先行]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-03｜支持｜[[GraphRAG系列02：LazyGraphRAG与本体先行]]
  - 官方文档｜2026-12-03｜支持｜[LazyGraphRAG: Setting a new standard for quality and cost](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)
- **复核**：2026-12-06 确认——依据：同一博客：数据 5,590 篇美联社新闻，100 道合成题（局部、全局各 50），指标 Comprehensiveness、Diversity、Empowerment，"an LLM used to compare pairs of answers head-to-head on each metric"

> 新闻摘要类问题看重覆盖面，这样评没有问题；"这台设备该怎么处置""这类故障的根因是什么"看重的是对不对，评测里没有专家写的标准答案，也没有事实准确率这一项。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 13e1774d
