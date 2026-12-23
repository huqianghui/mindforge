---
title: "L1 与 L2 是流水线上下游而非竞品——bad case 从 L1 就开始攒"
id: prompt-optimization-maturity-ladder-c02
tags:
  - wiki
  - claim
---

### Claim: L1 与 L2 是流水线上下游而非竞品——bad case 从 L1 就开始攒
- **ID**：prompt-optimization-maturity-ladder-c02
- **关于**：[[prompt-optimization-maturity-ladder]]、[[prompt-optimization-tool-selection]]
- **关于关系**：[[prompt-optimization-tool-selection]] `uses` [[prompt-optimization-maturity-ladder]]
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
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 APO/SkillOpt/成熟度（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> L1（prompt-optimizer 类）解决"没数据时把 prompt 写规范"，L2（APO/SkillOpt/DSPy）解决"有指标后持续压榨"。L1 人工迭代中的每个 bad case（输入 + 期望输出/失败原因）随手记下来就是未来评估集的种子——到需要 L2 时才从零造数据，成本高得多。

> 2026-12-23 合并重复 Claim：prompt-optimization-tool-selection-c04 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0c774df7
- 2026-12-23 12:58｜Claude Code（合并重复）｜关于 [[prompt-optimization-maturity-ladder]]→[[prompt-optimization-maturity-ladder]]…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 b9b72174
- 2026-12-23 13:02｜Claude Code（合并修复）｜关于关系 （无）→[[prompt-optimization-tool-selection]] …｜不变｜合并重复时漏并被删条目的「关于关系」，从 git 历史取回补上｜校验 aca984f3
