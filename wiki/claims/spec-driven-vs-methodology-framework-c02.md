---
title: "GSD/SpecKit/OpenSpec 只能三选一"
id: spec-driven-vs-methodology-framework-c02
tags:
  - wiki
  - claim
---

### Claim: GSD/SpecKit/OpenSpec 只能三选一
- **ID**：spec-driven-vs-methodology-framework-c02
- **关于**：[[spec-driven-vs-methodology-framework]]、[[framework-selection]]
- **来源**：[[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-06｜旁证｜[open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)｜只说明机制，不支撑判断
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]]
  - 官方文档｜2026-11-07｜支持｜[github.com/github/spec-kit](https://github.com/github/spec-kit)｜官方仓库
- **复核**：2026-12-06 待定——依据：本轮仍无官方表述：GSD 已迁 [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)（topics 含 spec-driven-development，与 SpecKit / OpenSpec 同类重叠成立）；"一个规划工具 + Superpowers"的组合说法只见于第三方（spec-coding.dev、specroot.io、bswen，后者注明 Superpowers 与 OpenSpec 合用"not officially documented"），不能单独支撑结论。连续两轮待定

> 三者功能高度重叠（都管"做什么"），Superpowers 管"怎么做"几乎必选搭配。

> 2026-12-23 合并重复 Claim：framework-selection-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/旁证、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 stale→active｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ffa2ac09
- 2026-12-23 13:07｜Claude Code（合并重复）｜关于 [[spec-driven-vs-methodology-framework]]→[[spec-driven-vs-methodology-framework]…；新增证据 官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 77fa5c62
