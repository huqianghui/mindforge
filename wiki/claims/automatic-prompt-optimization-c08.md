---
title: "APO 是成熟度阶梯 L2 的起点——迁移两前提：可量化 reward + 30~50 条数据起步"
id: automatic-prompt-optimization-c08
tags:
  - wiki
  - claim
---

### Claim: APO 是成熟度阶梯 L2 的起点——迁移两前提：可量化 reward + 30~50 条数据起步
- **ID**：automatic-prompt-optimization-c08
- **关于**：[[automatic-prompt-optimization]]、[[prompt-optimization-maturity-ladder]]
- **关于关系**：[[prompt-optimization-maturity-ladder]] `uses` [[automatic-prompt-optimization]]
- **来源**：[[Prompt优化系列02：成熟度阶梯]]
- **首次出现**：2026-07-30
- **最近更新**：2026-08-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-30｜支持｜[[Prompt优化系列02：成熟度阶梯]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：APO 成熟度阶梯

> 在 L0 vibe check → L1 LLM-judge → L2 数据闭环的三层阶梯（见 [[prompt-optimization-maturity-ladder]]）中，APO 属于 L2——算法自动闭合回路的最低门槛工具。迁移到 APO 的两前提：① 任务有可量化成功标准（能写出 reward 函数，纯品味类任务长期停 L1）；② 数据量过阈——< 10 条留 L1、30~50 条可试（必须降噪：多次采样取均值、train/val 分开）、100+ 条稳定。**降噪优先于扩量**：50 条 × 3 采样均值往往优于 150 条 × 1 次。评估集应从 L1 人工迭代阶段就开始攒 bad case。

> 2026-12-23 合并重复 Claim：prompt-optimization-maturity-ladder-c03 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f12a83fd
- 2026-12-23 12:58｜Claude Code（合并重复）｜引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 49e4cb1f
