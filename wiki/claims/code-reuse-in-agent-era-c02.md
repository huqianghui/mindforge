---
title: "现有框架均未直接解决代码复用"
id: code-reuse-in-agent-era-c02
tags:
  - wiki
  - claim
---

### Claim: 现有框架均未直接解决代码复用
- **ID**：code-reuse-in-agent-era-c02
- **关于**：[[code-reuse-in-agent-era]]、[[code-reuse-four-layer-defense]]
- **来源**：[[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：待验证
- **置信度**：0.5
- **状态**：outdated
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜反对｜[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)｜gstack 已在规划流程内置复用检查（见 code-reuse-in-agent-era-c04），与"均未解决"矛盾
  - 官方文档｜2026-11-24｜反对｜[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)｜gstack 已在规划流程内置复用检查（见 code-reuse-in-agent-era-c04），与"均未解决"矛盾
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]]
- **复核**：2026-11-24 退役——依据：[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)、[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)：gstack 的规划类 skill 已内置复用阶梯（写新代码前先停在第一个成立的台阶），方案模板要求列出复用的现有代码与模式。被下方"gstack 已在规划流程里内置复用检查"一条取代；Superpowers 与 Compound Engineering 本轮未查

> **已退役（2026-11-24）**：对 gstack 不再成立——它的 office-hours、plan-ceo-review、design-review 等 skill 都写入了"复用阶梯"，方案模板有"Reuses"一栏。替代结论见同页下一条。Superpowers 与 Compound Engineering 是否直接处理代码复用，本轮没有核对，不作结论；"CE 是知识复用不是代码复用"一句仍可参考。
>
> 原记录：Superpowers、gstack、Compound Engineering 没有一个直接解决代码复用——CE 是知识复用不是代码复用，单人场景下 CE 与 Claude Code memory 基本等价。

> 2026-12-23 合并重复 Claim：code-reuse-four-layer-defense-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/反对、官方文档/反对、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 04f995cd
- 2026-12-23 13:01｜Claude Code（合并重复）｜关于 [[code-reuse-in-agent-era]]→[[code-reuse-in-agent-era]]、[[code-reus…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 6840e770
