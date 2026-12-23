---
title: "项目复杂度应按 Context 信息量而非代码行数定级"
id: gsd-project-scale-selection-c01
tags:
  - wiki
  - claim
---

### Claim: 项目复杂度应按 Context 信息量而非代码行数定级
- **ID**：gsd-project-scale-selection-c01
- **关于**：[[gsd-project-scale-selection]]、[[framework-selection]]
- **来源**：[[Vibe-Coding系列06：GSD项目规模分级|Vibe Coding系列06]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列06：GSD项目规模分级|Vibe Coding系列06]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 Context Rot/GSD（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 50 行 LangGraph 编排文件可能比 500 行 CRUD 更复杂。

> 2026-12-23 合并重复 Claim：framework-selection-c03 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 92f7c481
- 2026-12-23 13:07｜Claude Code（合并重复）｜关于 [[gsd-project-scale-selection]]→[[gsd-project-scale-selection]]、[[frame…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 7a080e25
