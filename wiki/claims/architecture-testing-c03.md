---
title: "完整架构质量体系需要四层协作——从格式到约束到分析到 AI Review"
id: architecture-testing-c03
tags:
  - wiki
  - claim
---

### Claim: 完整架构质量体系需要四层协作——从格式到约束到分析到 AI Review
- **ID**：architecture-testing-c03
- **关于**：[[architecture-testing]]、[[four-layer-architecture-quality-gate]]
- **关于关系**：[[four-layer-architecture-quality-gate]] `implements` [[architecture-testing]]
- **来源**：[[Vibe-Coding系列11：架构测试全景]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列11：架构测试全景]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 ArchUnit（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> ArchUnit 只覆盖 Layer 2（分层约束）。完整体系：Layer 1 代码格式与 Lint → Layer 2 架构约束执行 → Layer 3 模块化与复用分析 → Layer 4 AI 辅助 Review。在 Vibe Coding 时代，Layer 4 和 Baseline MCP Server 正在成为最有价值的新增层。

> 2026-12-23 合并重复 Claim：four-layer-architecture-quality-gate-c01 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c1ebd115
- 2026-12-23 13:01｜Claude Code（合并重复）｜关于 architecture-testing→architecture-testing、four-layer-a…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 06bbd33d
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→four-layer-architecture-quality-gate `i…｜不变｜边 Claim 归位：论断说明 [[four-layer-architecture-quality-gate]] `implements` [[architecture-testing]]（2026-12-25 用户确认按预判写回）｜校验 0d081cd4
